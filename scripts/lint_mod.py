#!/usr/bin/env python3
"""
BeamGraph Static Mod Linter (v1.5.0-dev)
Checks an unpacked BeamNG.drive mod folder or a packed `.zip` before you launch the game.

Usage:
    python scripts/lint_mod.py path/to/mod_folder_or_zip [--ref <index folder>] [--no-ref]

Reference scope. A part may use nodes, node groups, materials, parts, meshes and powertrain devices that
are defined
  - in the mod itself (always known), or
  - in the base vehicle the mod adds to, or in vehicles/common. These are known only through the local
    index built by `python scripts/beamgraph.py extract`. The index in <vault>/_ref is used automatically
    when it exists; pass --ref for another location or --no-ref to ignore it.
With the index, an unresolved reference is an error. Without it, a mod that brings its own main part is
checked strictly against itself, and an add-on mod gets warnings, because its base vehicle is unknown.
Two exceptions stay warnings with the index: a powertrain input (official parts leave some unconnected) and
a mesh name when a mesh file of the base vehicle or of common could not be read (.cdae without a .dae).

Electrics names (props `func`, glowMap `simpleFunction`, hydros `inputSource`) are compared with the names the
index holds (game vehicle Lua and official JBeam) and the names the mod's own Lua and JBeam set or declare. An
unknown name is always a warning, because values can be created at run time. The check is off without the
index, for official archives, and when the mod's Lua writes values under a computed key.

The rules are tested against official content with `python scripts/beamgraph.py lint-vanilla`.
"""

import difflib
import json
import math
import re
import struct
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beamgraph  # noqa: E402  (tolerant JBeam/SJSON parser, index location)
import lint_content  # noqa: E402  (packing, HUD apps, Vue UI mods, levels, missions, translations, overwrites)

# Not needed for static checks; skipped when unpacking a .zip so large mods and official archives lint quickly.
HEAVY_EXT = {".dds", ".cdae", ".jpg", ".jpeg", ".ogg", ".wav", ".flac", ".mp3", ".ttf", ".otf", ".bin", ".blend",
             ".psd", ".xcf", ".mp4", ".webm"}
MAX_PER_BUCKET = 3  # findings of one kind per part before the rest are summarised
SUMMARY_TAIL = "more finding(s) of this kind not listed"
# Parts of the game itself that a mod may name without defining them. Only used when there is no index;
# with an index they are looked up in vehicles/common like every other part.
GAME_PARTS = {"occupant_generic"}


def _load_sloppy(path: Path):
    """Parse relaxed JSON (comments, optional commas) the way the game accepts it."""
    return beamgraph.load_sjson(path.read_bytes())


def _index_sets(ref, model: str):
    """Names defined by an indexed vehicle (or 'common'): nodes, node groups, materials, parts."""
    if ref is None:
        return None
    f = Path(ref) / "vehicles" / f"{model}.json"
    if not f.exists():
        return None
    try:
        doc = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    parts = doc.get("parts") or {}
    offered, variables = set(), set()
    for part in parts.values():
        for slot in part.get("slots") or []:
            offered.update(str(t) for t in (slot.get("allow") or []) if t)
            if slot.get("id"):
                offered.add(str(slot["id"]))
            for k in ((slot.get("options") or {}).get("variables") or {}):
                variables.add(str(k))
        variables.update((part.get("variables") or {}).keys())
    devices = {str(d["name"]) for part in parts.values() for d in part.get("powertrain") or [] if d.get("name")}
    return {"nodes": set(doc.get("node_ids") or []), "groups": set(doc.get("node_groups") or []),
            "materials": set(doc.get("material_names") or []), "parts": set(parts.keys()),
            "slot_types": offered, "variables": variables, "has_names": "node_ids" in doc,
            "devices": devices,
            # None = index written before mesh names were stored: the mesh check is skipped
            "meshes": set(doc["mesh_names"]) if "mesh_names" in doc else None,
            "meshes_complete": bool(doc.get("mesh_names_complete"))}


def _index_controllers(ref) -> set:
    if ref is None:
        return set()
    try:
        return set(json.loads((Path(ref) / "controllers.json").read_text(encoding="utf-8")))
    except (OSError, ValueError):
        return set()


def _index_electrics(ref):
    """Electrics value names of the index, or None when the index has none (older index, or no vehicle Lua found)."""
    if ref is None:
        return None
    try:
        names = json.loads((Path(ref) / "electrics.json").read_text(encoding="utf-8")).get("names")
    except (OSError, ValueError, AttributeError):
        return None
    return set(names) if names else None


def _mod_lua_electrics(work_root: Path) -> tuple[set, bool]:
    """Electrics names the mod's own Lua sets or reads (lua/ and vehicles/*/lua/), and whether that Lua also
    writes values under a computed key, in which case the names it creates cannot be listed."""
    names: set = set()
    computed = False
    for folder in [work_root / "lua", *sorted((work_root / "vehicles").glob("*/lua"))]:
        for lf in sorted(folder.rglob("*.lua")) if folder.is_dir() else []:
            try:
                found, dynamic = beamgraph.lua_electrics_names(lf.read_text(encoding="utf-8", errors="ignore"))
            except OSError:
                continue
            names.update(n for n, _pattern, _assigned in found)
            computed = computed or dynamic > 0
    return names, computed


def _walk_strings(obj):
    """Yield every string value (not key) nested anywhere in a JBeam structure."""
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _walk_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _walk_strings(v)


_ALL_NODES_CACHE: dict = {}


def _index_all_nodes(ref) -> set:
    """Node ids of every indexed vehicle (lazy, cached)."""
    if ref is None:
        return set()
    key = str(ref)
    if key not in _ALL_NODES_CACHE:
        try:
            _ALL_NODES_CACHE[key] = set(json.loads((Path(ref) / "all_nodes.json").read_text(encoding="utf-8")))
        except (OSError, ValueError):
            _ALL_NODES_CACHE[key] = set()
    return _ALL_NODES_CACHE[key]


_ALL_NAMES_CACHE: dict = {}


def _index_all_names(ref) -> dict:
    """Part, node group, material and mesh names of every indexed vehicle (lazy, cached). Tells a name that
    another official vehicle defines from a name that nothing defines."""
    empty = {"parts": set(), "groups": set(), "materials": set(), "meshes": set()}
    if ref is None:
        return empty
    key = str(ref)
    if key not in _ALL_NAMES_CACHE:
        out = empty
        for f in sorted((Path(ref) / "vehicles").glob("*.json")):
            try:
                doc = json.loads(f.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            out["parts"].update((doc.get("parts") or {}).keys())
            out["groups"].update(doc.get("node_groups") or [])
            out["materials"].update(str(m).lower() for m in doc.get("material_names") or [])
            out["meshes"].update(doc.get("mesh_names") or [])
        _ALL_NAMES_CACHE[key] = out
    return _ALL_NAMES_CACHE[key]


def _dedupe(msgs: list[str]) -> list[str]:
    return list(dict.fromkeys(msgs))


def strip_jbeam_jsonc(text: str) -> str:
    out = []
    i, n = 0, len(text)
    in_str = False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
        else:
            if c == '"':
                in_str = True
                out.append(c)
                i += 1
            elif c == "/" and i + 1 < n and text[i + 1] == "/":
                while i < n and text[i] != "\n":
                    i += 1
            elif c == "/" and i + 1 < n and text[i + 1] == "*":
                i += 2
                while i + 1 < n and not (text[i] == "*" and text[i + 1] == "/"):
                    i += 1
                i += 2
            else:
                out.append(c)
                i += 1
    cleaned = "".join(out)
    cleaned = re.sub(r",(\s*[}\]])", r"\1", cleaned)
    return cleaned


def is_pow2(x: int) -> bool:
    return x > 0 and (x & (x - 1)) == 0


def read_png_header(path: Path) -> tuple[int, int, int, int] | None:
    data = path.read_bytes()
    if len(data) < 29 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h, bit_depth, color_type = struct.unpack(">IIBB", data[16:26])
    return w, h, bit_depth, color_type


def parse_dae_info(dae_path: Path) -> tuple[set[str], set[str], str]:
    tree = ET.parse(dae_path)
    root = tree.getroot()
    ns = ""
    if root.tag.startswith("{"):
        ns = root.tag.split("}")[0] + "}"
    node_names: set[str] = set()
    mat_symbols: set[str] = set()
    up_axis = "UNKNOWN"

    up_el = root.find(f".//{ns}up_axis")
    if up_el is not None and up_el.text:
        up_axis = up_el.text.strip()

    for node in root.findall(f".//{ns}visual_scene//{ns}node"):
        name = node.attrib.get("name") or node.attrib.get("id")
        if name:
            node_names.add(name)
    for imat in root.findall(f".//{ns}instance_material"):
        sym = imat.attrib.get("symbol")
        if sym:
            mat_symbols.add(sym)
    return node_names, mat_symbols, up_axis


def _safe_float(val) -> float | None:
    if isinstance(val, bool):
        return None
    if isinstance(val, (int, float)):
        return float(val)
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def _table_rows(pobj: dict, key: str, vname: str, fname: str, pkey: str, errors: list[str], report_bad: bool = False) -> list:
    if key not in pobj:
        return []
    val = pobj.get(key)
    if not isinstance(val, list):
        if report_bad:
            errors.append(f"[{vname}] {fname}:{pkey} '{key}' must be a list (got {type(val).__name__})")
        return []
    return val[1:]


def lint_mod(target: Path, ref: Path | None = None, base_from_index: bool = True) -> dict:
    """Lint a mod folder or .zip.

    ref: index folder written by `beamgraph.py extract` (optional). With it, names defined by the base
    vehicle and by vehicles/common are known, so add-on parts can be checked strictly.
    base_from_index=False is for linting an official archive (`beamgraph.py lint-vanilla`): only
    vehicles/common is taken as known, the overwrite check is off, and a name that another official
    vehicle defines is counted in metrics["resolved_elsewhere"] and not reported.

    Returns errors, warnings, metrics and `suppressed`: the findings left out of the lists because one part
    had more than MAX_PER_BUCKET of a kind ({"level", "count", "sample"}).
    """
    errors: list[str] = []
    warnings: list[str] = []
    metrics: dict = {}
    suppressed_out: list[dict] = []
    official = not base_from_index  # the target is an official archive
    elsewhere: dict[str, int] = {}  # official mode: references that another official vehicle resolves
    virtual: set[str] = set()  # lower-case archive paths that exist but were not unpacked

    if not target.exists():
        errors.append(f"[INPUT] Target path does not exist: {target}")
        return {"errors": errors, "warnings": warnings, "metrics": metrics}

    tmp_dir = None
    work_root = target
    if target.is_file():
        if target.suffix.lower() != ".zip":
            errors.append(f"[INPUT] Expected a mod directory or .zip archive, got: {target.name}")
            return {"errors": errors, "warnings": warnings, "metrics": metrics}
        tmp_dir = tempfile.TemporaryDirectory()
        try:
            with zipfile.ZipFile(target, "r") as zf:
                for zi in zf.infolist():
                    if zi.is_dir():
                        continue
                    if Path(zi.filename).suffix.lower() in HEAVY_EXT:
                        virtual.add(zi.filename.replace("\\", "/").lower())
                        if zi.file_size == 0:
                            warnings.append(f"[EMPTY FILE] 0-byte file inside mod: {zi.filename}")
                        continue
                    try:
                        zf.extract(zi, tmp_dir.name)
                    except Exception as exc:  # one unreadable entry should not hide the rest of the mod
                        warnings.append(f"[ZIP] Could not unpack {zi.filename}: {exc}")
        except Exception as exc:
            tmp_dir.cleanup()
            errors.append(f"[ZIP] Failed to extract {target.name}: {exc}")
            return {"errors": errors, "warnings": warnings, "metrics": metrics}
        work_root = Path(tmp_dir.name)

    try:
        for fcheck in work_root.rglob("*"):
            if fcheck.is_file() and fcheck.stat().st_size == 0:
                warnings.append(f"[EMPTY FILE] 0-byte file inside mod: {fcheck.relative_to(work_root).as_posix()}")

        top_entries = sorted({p.name for p in work_root.iterdir() if not p.name.startswith(".")}
                             | {v.split("/")[0] for v in virtual})
        if not any(d in top_entries for d in ("vehicles", "levels", "lua", "art", "ui", "assets", "scripts", "gameplay",
                                              "settings", "trackEditor", "vehicleGroups", "locales")):
            errors.append(f"[VFS] Invalid archive root {top_entries} — expected a game folder such as vehicles/, levels/, lua/, ui/, art/ or gameplay/ at top level (no wrapper folder).")

        # The game's virtual file system is case-insensitive, so existence checks are too.
        present = {f.relative_to(work_root).as_posix().lower() for f in work_root.rglob("*") if f.is_file()} | virtual

        def exists(vfs_path: str) -> bool:
            rel = vfs_path.replace("\\", "/").lstrip("/").lower()
            if rel in present:
                return True
            stem, dot, _ext = rel.rpartition(".")
            return bool(dot) and (stem + ".dds") in present

        # Things one folder of a mod may use from another folder of the same mod (e.g. meshes and materials kept
        # in vehicles/common/<mod>/ and used by parts in vehicles/<car>/).
        mod_meshes: set[str] = set()
        mod_mats: set[str] = set()
        mod_parts: set[str] = set()
        mod_slot_types: set[str] = set()
        mod_vars: set[str] = set()
        mod_controllers: set[str] = set()
        mod_electrics, lua_computes_names = _mod_lua_electrics(work_root)
        vroot = work_root / "vehicles"
        if vroot.is_dir():
            for dae in vroot.rglob("*.dae"):
                try:
                    mod_meshes.update(parse_dae_info(dae)[0])
                except Exception:
                    pass
            for mf in vroot.rglob("*.json"):
                if mf.name.lower().endswith("materials.json"):
                    try:
                        md = _load_sloppy(mf)
                        if isinstance(md, dict):
                            for mk, mv in md.items():
                                mod_mats.add(str(mk))
                                if isinstance(mv, dict) and isinstance(mv.get("mapTo"), str):
                                    mod_mats.add(mv["mapTo"])
                    except Exception:
                        pass
            for jf in vroot.rglob("*.jbeam"):
                try:
                    jd = _load_sloppy(jf)
                except Exception:
                    continue
                if not isinstance(jd, dict):
                    continue
                for pk, pv in jd.items():
                    if not isinstance(pv, dict):
                        continue
                    mod_parts.add(pk)
                    mod_electrics.update(beamgraph.jbeam_electrics_declared(pv))
                    for row in (pv.get("slots2") or [])[1:] if isinstance(pv.get("slots2"), list) else []:
                        if isinstance(row, list) and len(row) >= 2:
                            mod_slot_types.add(str(row[0]))
                            mod_slot_types.update(str(t) for t in (row[1] if isinstance(row[1], list) else [row[1]]) if t)
                            for cell in row:
                                if isinstance(cell, dict) and isinstance(cell.get("variables"), dict):
                                    mod_vars.update(cell["variables"].keys())
                    for row in (pv.get("slots") or [])[1:] if isinstance(pv.get("slots"), list) else []:
                        if isinstance(row, list) and row:
                            mod_slot_types.add(str(row[0]))
                    for row in (pv.get("variables") or [])[1:] if isinstance(pv.get("variables"), list) else []:
                        if isinstance(row, list) and row and isinstance(row[0], str):
                            mod_vars.add(row[0])
        mod_actions: set[str] = set()
        for imf in work_root.rglob("*.interaction.json"):
            try:
                im = _load_sloppy(imf)
                if isinstance(im, dict):
                    mod_actions.update(str(k) for k in im)
                    if isinstance(im.get("actions"), dict):
                        mod_actions.update(str(k) for k in im["actions"])
            except Exception:
                pass
        cdir = work_root / "lua" / "vehicle" / "controller"
        if cdir.is_dir():
            for lf in cdir.rglob("*.lua"):
                mod_controllers.add(lf.relative_to(cdir).with_suffix("").as_posix())
        if vroot.is_dir():  # vehicles can also ship their own controllers in vehicles/<name>/lua/controller/
            for vcd in vroot.glob("*/lua/controller"):
                for lf in vcd.rglob("*.lua"):
                    mod_controllers.add(lf.relative_to(vcd).with_suffix("").as_posix())
        game_controllers = _index_controllers(ref)
        game_controller_names = {c.split("/")[-1] for c in game_controllers}
        official_paths = lint_content.load_official_paths(ref)

        def game_has_controller(name: str) -> bool:
            # the game relocates some controllers into subfolders and keeps the old short name working;
            # controllers can also ship inside vehicles/common
            if name in game_controllers or name.split("/")[-1] in game_controller_names:
                return True
            return any(f"{root}/{name.lower()}.lua" in official_paths
                       for root in ("lua/vehicle/controller", "vehicles/common/lua/controller"))

        def in_game(vfs_path: str) -> bool:
            """True when the game itself ships this file (index only), so a mod need not."""
            rel = vfs_path.replace("\\", "/").lstrip("/").lower()
            stem, dot, _ext = rel.rpartition(".")
            return rel in official_paths or (bool(dot) and (stem + ".dds") in official_paths)

        # A .cdae shipped without its .dae cannot be read, so the mesh names of that file are unknown.
        mod_cdae_only = sorted(pp for pp in present if pp.startswith("vehicles/") and pp.endswith(".cdae")
                               and pp[:-5] + ".dae" not in present)
        present_dirs: set[str] = set()

        # Electrics names are checked for mods only, and only when the mod's Lua does not build names at run time.
        game_electrics = None if (official or lua_computes_names) else _index_electrics(ref)
        known_electrics = sorted(game_electrics | mod_electrics) if game_electrics else []

        idx_common = _index_sets(ref, "common")
        index_has_names = bool(idx_common and idx_common["has_names"])
        metrics["index"] = str(ref) if index_has_names else None

        # ------------------------------------------------------------------
        # VEHICLE MOD AUDIT
        # ------------------------------------------------------------------
        veh_base = work_root / "vehicles"
        if veh_base.exists() and veh_base.is_dir():
            for veh_dir in sorted(p for p in veh_base.iterdir() if p.is_dir()):
                vname = veh_dir.name
                metrics["vehicle"] = vname
                rel_prefix = f"vehicles/{vname.lower()}/"

                # Findings of the same kind in the same part are capped so one root cause cannot flood the report.
                bucket_counts: dict = {}
                suppressed: dict = {}

                def report(level: str, bucket: str, msg: str) -> None:
                    n = bucket_counts.get(bucket, 0) + 1
                    bucket_counts[bucket] = n
                    if n <= MAX_PER_BUCKET:
                        (errors if level == "error" else warnings).append(msg)
                    else:
                        suppressed.setdefault((level, bucket), [0, msg])[0] += 1

                # Names known from outside this mod (base vehicle and vehicles/common, via the index)
                idx_base = _index_sets(ref, vname) if (base_from_index and vname != "common") else None
                ext = {"nodes": set(), "groups": set(), "materials": set(), "parts": set(), "slot_types": set(),
                       "variables": set(), "devices": set()}
                for src in (idx_common, idx_base):
                    if src:
                        for k in ext:
                            ext[k] |= src[k]

                # 1. info.json (only required for a vehicle of its own; add-on mods have none)
                info_json = veh_dir / "info.json"
                has_info = info_json.exists()
                if has_info:
                    try:
                        info_data = _load_sloppy(info_json)
                        if not isinstance(info_data, dict):
                            errors.append(f"[{vname}] Invalid info.json: root must be a JSON object (got {type(info_data).__name__})")
                        else:
                            for req in ("Name", "Type"):
                                if req not in info_data:
                                    warnings.append(f"[{vname}] info.json missing recommended field '{req}'")
                    except Exception as exc:
                        errors.append(f"[{vname}] Invalid info.json: {exc}")

                # 2. Collada (.dae) inspection
                dae_meshes: set[str] = set()
                dae_mats: set[str] = set()
                dae_files = list(veh_dir.rglob("*.dae"))
                metrics["dae_files"] = len(dae_files)
                for dae in dae_files:
                    try:
                        meshes, mats, up_axis = parse_dae_info(dae)
                        dae_meshes.update(meshes)
                        dae_mats.update(mats)
                        if up_axis != "Z_UP":
                            warnings.append(f"[{vname}] {dae.name} up_axis is {up_axis} (expected Z_UP)")
                    except Exception as exc:
                        errors.append(f"[{vname}] Failed to parse {dae.name}: {exc}")
                metrics["dae_meshes"] = sorted(dae_meshes)
                dae_meshes |= mod_meshes  # meshes may sit in another folder of the same mod

                # 3. Materials (every *materials.json in the vehicle folder) & textures
                mat_defs: dict = {}
                mat_mapto: set[str] = set()
                mat_files = sorted(f for f in veh_dir.rglob("*.json") if f.name.lower().endswith("materials.json"))
                for mat_file in mat_files:
                    label = mat_file.name if mat_file.parent == veh_dir else mat_file.relative_to(veh_dir).as_posix()
                    try:
                        parsed_mats = _load_sloppy(mat_file)
                        if not isinstance(parsed_mats, dict):
                            errors.append(f"[{vname}] Invalid {label}: root must be a JSON object (got {type(parsed_mats).__name__})")
                        else:
                            mat_defs.update(parsed_mats)
                    except Exception as exc:
                        errors.append(f"[{vname}] Invalid {label}: {exc}")

                tex_refs: set[str] = set()
                dds_refs: set[str] = set()
                tex_targets: set[str] = set()  # "@name" maps: textures drawn at run time (screens, gauges)
                for mkey, mobj in mat_defs.items():
                    if not isinstance(mobj, dict):
                        errors.append(f"[{vname}] Material '{mkey}' must be a JSON object (got {type(mobj).__name__})")
                        continue
                    if "version" in mobj and mobj.get("version") != 1.5:
                        report("warning", "mat-version", f"[{vname}] Material '{mkey}' is not Materials v1.5 (version: 1.5)")
                    map_to = mobj.get("mapTo")
                    if isinstance(map_to, str) and map_to:
                        mat_mapto.add(map_to)
                    stages = mobj.get("Stages", [])
                    if not isinstance(stages, list):
                        errors.append(f"[{vname}] Material '{mkey}' Stages must be a list (got {type(stages).__name__})")
                        stages = []
                    for idx, st in enumerate(stages):
                        if not isinstance(st, dict) or not st:
                            continue
                        if "emissiveMap" in st and "emissiveIntensityNits" not in st and mobj.get("version") == 1.5:
                            report("warning", "emissive-nits", f"[{vname}] Material '{mkey}' Stage[{idx}] has emissiveMap without v0.39+ emissiveIntensityNits")
                        for tk, tv in st.items():
                            if tk.endswith("Map") and isinstance(tv, str) and tv.startswith("@"):
                                tex_targets.add(tv)
                            elif tk.endswith("Map") and isinstance(tv, str) and tv:
                                if tv.lower().endswith(".dds"):
                                    dds_refs.add(tv)
                                tex_refs.add(tv)
                                rel_tv = tv.replace("\\", "/").lstrip("/").lower()
                                if not exists(tv) and not in_game(tv):
                                    if rel_tv.startswith(rel_prefix):
                                        report("error" if (has_info and not index_has_names) else "warning", "tex-missing",
                                               f"[{vname}] Missing texture file referenced by '{mkey}': '{tv}'")
                                    # textures in other folders (vehicles/common, the base game) cannot be checked here
                if dds_refs:
                    # The docs ask for the .png name. Older official materials name the .dds (game 0.40.6.0), and it
                    # works, so this is one line per vehicle folder.
                    warnings.append(f"[{vname}] {len(dds_refs)} material texture path(s) name a .dds file, e.g. '{sorted(dds_refs)[0]}'. The docs ask for the .png name; the game then picks the cooked .dds by itself")

                # 4. PNG Texture Cooker Compliance Audit
                png_files = list(veh_dir.rglob("*.png"))
                metrics["png_files"] = len(png_files)
                for png in png_files:
                    rel_png = png.relative_to(veh_dir).as_posix()
                    if " " in png.name:
                        errors.append(f"[{vname}] Texture filename contains spaces: {rel_png}")
                    hdr = read_png_header(png)
                    if not hdr:
                        errors.append(f"[{vname}] Corrupt PNG header: {rel_png}")
                        continue
                    w, h, depth, ctype = hdr
                    is_tex_map = any(png.name.endswith(s) for s in (".color.png", ".normal.png", ".data.png", ".dataR.png"))
                    if is_tex_map:
                        if w < 16 or h < 16:
                            errors.append(f"[{vname}] Texture smaller than 16x16: {rel_png} ({w}x{h})")
                        if not (is_pow2(w) and is_pow2(h)):
                            errors.append(f"[{vname}] Non-power-of-two texture: {rel_png} ({w}x{h})")
                        if depth != 8:
                            errors.append(f"[{vname}] Texture bit depth is {depth} (expected 8-bit): {rel_png}")
                        if png.name.endswith(".data.png") and any(
                            tag in png.name for tag in ("_r.data.png", "_m.data.png", "_ao.data.png", "_o.data.png", "_cc.data.png")
                        ):
                            if ctype != 0:
                                errors.append(f"[{vname}] Single-channel .data.png is NOT 8-bit Grayscale (color_type={ctype}, cooks to BC7 instead of BC4, 2-4x the VRAM): {rel_png}")

                dds_count = len(list(veh_dir.rglob("*.dds"))) + sum(1 for v in virtual if v.startswith(rel_prefix) and v.endswith(".dds"))
                metrics["dds_files"] = dds_count
                if png_files and not dds_count and any(p.name.endswith((".color.png", ".normal.png", ".data.png", ".dataR.png")) for p in png_files):
                    warnings.append(f"[{vname}] No pre-cooked .dds files found (recommended for release ZIPs so players skip runtime Texture Cooker)")

                # Skia License Plate templates (*.sktemplate.json)
                for sk_file in sorted(veh_dir.rglob("*.sktemplate.json")):
                    try:
                        sk = _load_sloppy(sk_file)
                        if not isinstance(sk, dict):
                            errors.append(f"[{vname}] Invalid Skia template {sk_file.name}: root must be a JSON object (got {type(sk).__name__})")
                            continue
                        if sk.get("version") != 3:
                            errors.append(f"[{vname}] {sk_file.name} Skia template must set version: 3")
                        if sk.get("type") != "licenseplate":
                            warnings.append(f"[{vname}] {sk_file.name} Skia template type is not 'licenseplate'")
                        fmts = sk.get("format", {})
                        if not isinstance(fmts, dict):
                            errors.append(f"[{vname}] {sk_file.name} 'format' must be a JSON object")
                            fmts = {}
                        for fk, fobj in fmts.items():
                            bg = fobj.get("background", "") if isinstance(fobj, dict) else ""
                            if isinstance(bg, str) and (":" in bg or "\\" in bg):
                                errors.append(f"[{vname}] {sk_file.name} format '{fk}' background uses absolute/Windows path: {bg}")
                    except Exception as exc:
                        errors.append(f"[{vname}] Invalid Skia template {sk_file.name}: {exc}")

                # 5. JBeam: first pass collects everything the mod defines
                all_parts: dict = {}
                all_nodes: dict[str, tuple[float | None, float | None, float | None, float]] = {}
                all_node_groups: set[str] = set()
                all_beam_pairs: list[tuple[str, str, float, float, str]] = []
                all_wheels: set[str] = set()
                all_rails: set[str] = set()
                powertrain_devices: dict[str, tuple[str, str, int | str, dict]] = {}
                slots_declared: dict[str, str] = {}
                has_main_slot = False
                has_controller = False
                max_fuel_capacity = 0.0

                def add_groups(g) -> None:
                    if isinstance(g, str) and g:
                        all_node_groups.add(g)
                    elif isinstance(g, list):
                        all_node_groups.update(str(x) for x in g if x)

                for jf in sorted(veh_dir.rglob("*.jbeam")):
                    try:
                        jdata = _load_sloppy(jf)
                    except Exception as exc:
                        errors.append(f"[{vname}] JBeam parse failure in {jf.name}: {exc}")
                        continue
                    if not isinstance(jdata, dict):
                        errors.append(f"[{vname}] {jf.name} root must be a JSON object (got {type(jdata).__name__})")
                        continue

                    for pkey, pobj in jdata.items():
                        if not isinstance(pobj, dict):
                            continue
                        all_parts[pkey] = (jf.name, pobj)
                        st = pobj.get("slotType")
                        if not st:
                            errors.append(f"[{vname}] {jf.name}:{pkey} missing required 'slotType'")
                        if isinstance(pobj.get("mainTank"), dict) and isinstance(pobj["mainTank"].get("fuelCapacity"), (int, float)):
                            max_fuel_capacity = max(max_fuel_capacity, float(pobj["mainTank"]["fuelCapacity"]))
                        is_main_part = st == "main" or (isinstance(st, list) and "main" in st)
                        if is_main_part:
                            has_main_slot = True

                        # Occupants: per the official docs and the game files, `occupantSlots` exists only in the game's
                        # own `occupant_generic` part. Mods add a slots2 'seat_occupant' row per seat plus `occupantSystem`.
                        if "occupantSlots" in pobj and vname != "common":
                            warnings.append(f"[{vname}] {jf.name}:{pkey} authors an 'occupantSlots' section (internal to the game's occupant_generic part; use a slots2 'seat_occupant' row per seat plus 'occupantSystem' instead)")

                        for crow in _table_rows(pobj, "cargoStorage", vname, jf.name, pkey, errors, report_bad=True):
                            if isinstance(crow, list) and len(crow) >= 2:
                                cname = str(crow[1])
                                cblk = pobj.get(cname, {})
                                ctypes = cblk.get("cargoTypes", []) if isinstance(cblk, dict) else []
                                if not isinstance(ctypes, list):
                                    ctypes = []
                                if "passenger" in ctypes and len(ctypes) > 1:
                                    errors.append(f"[{vname}] {jf.name}:{pkey} cargoStorage '{cname}' mixes 'passenger' with freight types")
                                if any(t in ctypes for t in ("parcel", "fluid", "dryBulk")) and "cargo_load_" not in pkey:
                                    report("warning", "cargo-name", f"[{vname}] {jf.name}:{pkey} has freight cargoStorage without 'cargo_load_' in part key (may not appear in the correct Career shop category)")

                        for row in _table_rows(pobj, "controller", vname, jf.name, pkey, errors, report_bad=True):
                            if isinstance(row, list) and row and row[0] in ("vehicleController", "dummy"):
                                has_controller = True

                        for row in _table_rows(pobj, "slots", vname, jf.name, pkey, errors, report_bad=True):
                            if isinstance(row, list) and len(row) >= 2:
                                slots_declared[str(row[0])] = str(row[1])
                        for row in _table_rows(pobj, "slots2", vname, jf.name, pkey, errors, report_bad=True):
                            if isinstance(row, list) and len(row) >= 4:
                                slots_declared[str(row[0])] = str(row[3])

                        # Nodes, with scope tracking. Options may sit in modifier rows or inline at the end of a row.
                        n_weight = 1.0
                        for row in _table_rows(pobj, "nodes", vname, jf.name, pkey, errors, report_bad=True):
                            if isinstance(row, dict):
                                nw = _safe_float(row.get("nodeWeight"))
                                if nw is not None:
                                    n_weight = nw
                                if "group" in row:
                                    add_groups(row["group"])
                            elif isinstance(row, list) and len(row) >= 4:
                                nid = str(row[0])
                                x, y, z = _safe_float(row[1]), _safe_float(row[2]), _safe_float(row[3])
                                w = n_weight
                                for cell in row[4:]:
                                    if isinstance(cell, dict):
                                        rw = _safe_float(cell.get("nodeWeight"))
                                        if rw is not None:
                                            w = rw
                                        if "group" in cell:
                                            add_groups(cell["group"])
                                all_nodes[nid] = (x, y, z, w)

                        for row in _table_rows(pobj, "powertrain", vname, jf.name, pkey, errors, report_bad=True):
                            if isinstance(row, list) and len(row) >= 4:
                                extra = row[4] if len(row) >= 5 and isinstance(row[4], dict) else {}
                                try:
                                    inp_idx: int | str = int(row[3])
                                except (TypeError, ValueError):
                                    inp_idx = str(row[3])
                                powertrain_devices[str(row[1])] = (str(row[0]), str(row[2]), inp_idx, extra)

                        if isinstance(pobj.get("rails"), dict):
                            all_rails.update(pobj["rails"].keys())
                        # a shaft's connectedWheel may also name a rotator or a hubWheel
                        for wkey in ("rotators", "hubWheels"):
                            for row in _table_rows(pobj, wkey, vname, jf.name, pkey, errors):
                                if isinstance(row, list) and row and isinstance(row[0], str):
                                    all_wheels.add(row[0])

                        pw_scope: dict = {}
                        for row in _table_rows(pobj, "pressureWheels", vname, jf.name, pkey, errors, report_bad=True):
                            if isinstance(row, dict):
                                pw_scope.update(row)
                                for gk in ("hubGroup", "group"):
                                    if gk in row:
                                        add_groups(row[gk])
                            elif isinstance(row, list) and len(row) >= 8:
                                wname = str(row[0])
                                all_wheels.add(wname)
                                add_groups(row[1])
                                add_groups(row[2])
                                opts = dict(pw_scope)
                                for cell in row[8:]:
                                    if isinstance(cell, dict):
                                        opts.update(cell)
                                nr = opts.get("numRays")
                                if isinstance(nr, int) and not isinstance(nr, bool):
                                    if nr % 2 != 0:
                                        # Official hub/brake parts carry odd numRays (3, 5) alongside wheel/tire parts that set
                                        # an even value, so an odd value in one part is not an error by itself (game 0.40.6.0).
                                        report("warning", "numrays", f"[{vname}] pressureWheel '{wname}' has odd numRays={nr} (the docs ask for an even value on the assembled wheel; fine if a wheel/tire part sets it)")
                                    elif nr > 24:
                                        report("warning", "numrays", f"[{vname}] pressureWheel '{wname}' numRays={nr} is above anything used in official content (max 24)")
                                for dk in ("hubTreadBeamDamp", "hubPeripheryBeamDamp", "hubSideBeamDamp"):
                                    dv = _safe_float(opts.get(dk))
                                    if dv is not None and dv >= 15:
                                        report("warning", "hubdamp", f"[{vname}] pressureWheel '{wname}' {dk}={dv} is high (docs recommend < 10)")

                # What kind of mod is this, and how strictly can references be checked?
                is_vehicle = has_main_slot                      # brings its own main part
                base_known = index_has_names and (idx_base is not None or not base_from_index)
                strict = is_vehicle or base_known
                metrics["mode"] = ("vehicle" if is_vehicle else "add-on") + ("+index" if index_has_names else "")
                unchecked = 0

                known_nodes = set(all_nodes) | ext["nodes"]
                # Node ids can be built at load time: "$='seatGeneric1l_'..$seatID", or "$.03" where the game puts a
                # prefix in place of "$." (official ids such as "log1_03" and "1L_23l" come from "$.03" and "$._23l").
                # Such nodes cannot be matched exactly, so a reference that fits one of these shapes is accepted.
                dyn_prefixes = tuple(sorted({m.group(1) for n in known_nodes for m in [re.match(r"\$='([^']+)'\.\.", n)] if m}))
                dyn_suffixes = tuple(sorted({n[2:] for n in (known_nodes | (_index_all_nodes(ref) if index_has_names else set())) if n.startswith("$.") and len(n) > 2}))

                def node_known(nid: str) -> bool:
                    if nid in known_nodes or nid.startswith("$"):
                        return True
                    if (dyn_prefixes and nid.startswith(dyn_prefixes)) or (dyn_suffixes and nid.endswith(dyn_suffixes)):
                        return True
                    # "$.name" expands to $prefix + name + $suffix (lua/common/jbeam/variables.lua), so the name can
                    # also sit in the middle; only accepted for names long enough not to match by accident.
                    return any(len(n) >= 3 and n in nid for n in dyn_suffixes)

                known_groups = all_node_groups | ext["groups"]
                known_mats = set(mat_defs) | mat_mapto | ext["materials"] | mod_mats
                # The game generates a material for every glowMap key (docs: glowMaps), so a Collada slot named like a
                # glowMap key needs no materials.json entry. Official vehicles dropped most of these dummies in 0.41.
                known_mats |= {str(k) for _f, p in all_parts.values() if isinstance(p, dict)
                               and isinstance(p.get("glowMap"), dict) for k in p["glowMap"]}
                known_mats_lc = {m.lower() for m in known_mats}  # the game matches material names without case
                known_parts = set(all_parts) | ext["parts"] | mod_parts
                game_names = _index_all_names(ref) if (official and index_has_names) else None

                def mat_known(name: str) -> bool:
                    return name.lower() in known_mats_lc

                def defined_elsewhere(kind: str, name: str) -> bool:
                    """Official archives only: another official vehicle defines this name. Counted, not reported."""
                    if game_names is None or (name.lower() if kind == "materials" else name) not in game_names[kind]:
                        return False
                    elsewhere[kind] = elsewhere.get(kind, 0) + 1
                    return True

                def soft_ref(bucket: str, msg: str) -> None:
                    """A reference to a material: these can also live in shared game files outside any vehicle archive
                    (official vehicles do this), so it is an error only for a self-contained vehicle checked on its own."""
                    report("error" if (is_vehicle and not index_has_names) else "warning", bucket, msg)

                def ref_issue(bucket: str, msg: str) -> None:
                    """An unresolved cross-reference: an error when everything it could refer to is known."""
                    nonlocal unchecked
                    if strict:
                        report("error", bucket, msg)
                    else:
                        unchecked += 1
                        report("warning", bucket, msg)

                if has_info and not has_main_slot:
                    errors.append(f"[{vname}] No root part with slotType == 'main'")
                if is_vehicle and not has_info:
                    errors.append(f"[{vname}] Missing info.json")
                # With an index the materials may come from vehicles/common; unresolved slots are reported one by one below.
                if is_vehicle and dae_files and not mat_files and not index_has_names:
                    errors.append(f"[{vname}] Missing main.materials.json")
                # Official props and trailers have no vehicleController, even some with hydraulic or pneumatic powertrain
                # devices; everything with a combustion engine or a gearbox has one (game 0.40.6.0).
                has_drive = any(t == "combustionEngine" or t.endswith("Gearbox") for t, _i, _x, _e in powertrain_devices.values())
                if is_vehicle and not has_controller and (has_drive or not index_has_names):
                    errors.append(f"[{vname}] Missing mandatory vehicleController or dummy controller")

                for sym in sorted(dae_mats):
                    # Collada exporters append "-material" to the slot symbol; mapTo holds the plain name.
                    if not mat_known(sym) and not mat_known(sym.removesuffix("-material")) \
                            and not defined_elsewhere("materials", sym.removesuffix("-material")):
                        soft_ref("dae-mat", f"[{vname}] Collada material slot '{sym}' has no matching mapTo in any materials.json of this mod")

                # Second JBeam pass: cross-references
                total_mass = sum(v[3] for v in all_nodes.values())
                metrics["node_count"] = len(all_nodes)
                metrics["chassis_node_mass_kg"] = round(total_mass, 2)
                max_omega_ratio = 0.0
                beam_count = 0
                unknown_meshes: set[str] = set()
                unread_meshes: set[str] = set()
                weak_levers = 0

                # Mesh names. With an index that stores them, a name is looked up in the mod, the base vehicle and
                # vehicles/common. It is an error only when every mesh file of all three could be read.
                mesh_srcs = [src for src in (idx_common, idx_base) if src]
                mesh_index = index_has_names and all(src["meshes"] is not None for src in mesh_srcs)
                known_meshes = set(dae_meshes)
                if mesh_index:
                    for src in mesh_srcs:
                        known_meshes |= src["meshes"]
                unread = [where_ for where_, bad in (("this mod", bool(mod_cdae_only)),
                                                     ("vehicles/common", bool(idx_common) and not idx_common["meshes_complete"]),
                                                     (f"the base vehicle '{vname}'", bool(idx_base) and not idx_base["meshes_complete"]))
                          if bad]
                mesh_scope = "this mod's .dae files" + ((f", '{vname}'" if idx_base else "") + " or vehicles/common" if mesh_index else "")

                def need_mesh(bucket: str, mname: str, what: str) -> None:
                    if mname.startswith("$") or mname in known_meshes:  # "$..." is a variable or an expression
                        return
                    if mesh_index:
                        if unread:
                            unread_meshes.add(mname)
                        elif not defined_elsewhere("meshes", mname):
                            report("warning" if official else "error", bucket, f"[{vname}] {what} '{mname}' is not in {mesh_scope}")
                    elif is_vehicle and not index_has_names:
                        if dae_meshes:
                            report("error", bucket, f"[{vname}] {what} '{mname}' not found in this mod's .dae files")
                    elif dae_meshes:
                        unknown_meshes.add(mname)

                check_base = base_from_index and base_known and vname != "common"
                offered_types = mod_slot_types | ext["slot_types"]
                known_vars = mod_vars | ext["variables"]
                for pkey, (fname, pobj) in all_parts.items():
                    where = f"{fname}:{pkey}"

                    # --- checks that matter most for parts added to an existing vehicle ---
                    st_list = pobj.get("slotType")
                    st_list = [str(x) for x in (st_list if isinstance(st_list, list) else [st_list]) if x]
                    if check_base and st_list and "main" not in st_list and not any(t in offered_types for t in st_list):
                        report("error", "slot-type", f"[{vname}] {where} has slotType {st_list}, but no slot of '{vname}', vehicles/common or this mod accepts it, so the part can never be fitted")
                    if base_from_index and index_has_names and pkey in ext["parts"]:
                        report("error", "override", f"[{vname}] {where} has the same part name as an official part. BeamNG's rules forbid overriding default parts: give it a unique name")
                    for fmt, d_idx in (("slots2", 3), ("slots", 1)):
                        for row in _table_rows(pobj, fmt, vname, fname, pkey, errors):
                            if isinstance(row, list) and len(row) > d_idx and isinstance(row[d_idx], str) and row[d_idx] and not row[d_idx].startswith("$"):
                                if row[d_idx] in GAME_PARTS and not index_has_names:
                                    continue
                                if row[d_idx] not in known_parts and not defined_elsewhere("parts", row[d_idx]):
                                    # A warning when the whole mod is visible and the name is nowhere in it; official
                                    # vehicles point at parts in other vehicle folders, so it is not an error there.
                                    report("error" if (check_base and row[d_idx] not in ext["parts"]) else "warning", f"{where}|slotdefault",
                                           f"[{vname}] {where} slot '{row[0]}' has default part '{row[d_idx]}', which is not defined in this mod, its base vehicle or vehicles/common")
                    for row in _table_rows(pobj, "controller", vname, fname, pkey, errors):
                        if isinstance(row, list) and row and isinstance(row[0], str) and game_controllers:
                            if row[0] not in mod_controllers and not game_has_controller(row[0]):
                                report("error", "controller", f"[{vname}] {where} lists controller '{row[0]}', but neither the game nor this mod has lua/vehicle/controller/{row[0]}.lua")
                    for row in _table_rows(pobj, "actionsEnabled", vname, fname, pkey, errors):
                        # The game's own actions are not in the index, so an official archive cannot be checked.
                        if isinstance(row, list) and row and isinstance(row[0], str) and mod_actions and row[0] not in mod_actions and not official:
                            report("warning", f"{where}|action", f"[{vname}] {where} enables action '{row[0]}', which this mod's interaction maps do not define (fine if it is an action of the base game)")
                    for sval in _walk_strings(pobj):
                        if sval.startswith("local://local/"):
                            lrel = sval[len("local://local/"):].lstrip("/")
                            if not present_dirs:
                                present_dirs.update(pp.rsplit("/", 1)[0] for pp in present if "/" in pp)
                            # only checkable when the mod itself contains that folder; other folders belong to the game
                            if "/" in lrel and lrel.rsplit("/", 1)[0].lower() in present_dirs and not exists(lrel):
                                report("error", "localfile", f"[{vname}] {where} points to '{sval}', but that file is not in the mod")
                        elif sval.startswith("@") and len(sval) > 1 and sval not in tex_targets and not mat_known(sval[1:]) \
                                and (mod_mats or index_has_names) and not official:
                            # "@name" is a texture drawn at run time. A material shows it by using "@name" as a map. The
                            # index does not store the maps of the base vehicle's materials, so this stays a warning.
                            report("warning", f"{where}|atmat", f"[{vname}] {where} draws to '{sval}', which no material of this mod uses as a map (fine if a material of the base vehicle does)")
                        elif re.fullmatch(r"\$[A-Za-z_]\w*", sval) and sval not in known_vars and index_has_names and check_base:
                            report("warning", f"{where}|var", f"[{vname}] {where} uses variable '{sval}', which no 'variables' table of this mod or its base vehicle defines")

                    def need_node(nid, what: str) -> bool:
                        nid = str(nid)
                        if node_known(nid):
                            return True
                        if index_has_names and nid in _index_all_nodes(ref):
                            # Official parts do this too (shared trailers, cargo, parts reused across models): the beam
                            # only exists when that other vehicle's part is present.
                            if official:
                                elsewhere["nodes"] = elsewhere.get("nodes", 0) + 1
                                return False
                            report("warning", f"{where}|xnode", f"[{vname}] {where} {what} '{nid}' (not in this vehicle or vehicles/common, but another official vehicle defines a node with this name)")
                            return False
                        ref_issue(f"{where}|node", f"[{vname}] {where} {what} '{nid}'")
                        return False

                    b_spring = 500000.0
                    b_damp = 50.0
                    b_optional = False
                    active_deform_ratio = ""
                    for row in _table_rows(pobj, "beams", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, dict):
                            bs = _safe_float(row.get("beamSpring"))
                            if bs is not None:
                                b_spring = bs
                            bd = _safe_float(row.get("beamDamp"))
                            if bd is not None:
                                b_damp = bd
                            if "deformationTriggerRatio" in row:
                                active_deform_ratio = row["deformationTriggerRatio"]
                            if "optional" in row:
                                b_optional = bool(row["optional"])
                        elif isinstance(row, list) and len(row) >= 2:
                            beam_count += 1
                            n1, n2 = str(row[0]), str(row[1])
                            row_spring = b_spring
                            row_optional = b_optional
                            for cell in row[2:]:
                                if isinstance(cell, dict):
                                    rs = _safe_float(cell.get("beamSpring"))
                                    if rs is not None:
                                        row_spring = rs
                                    if "optional" in cell:
                                        row_optional = bool(cell["optional"])
                            if not row_optional:  # {"optional":true} marks beams whose nodes may be absent
                                need_node(n1, "beam references missing node")
                                need_node(n2, "beam references missing node")
                            if n1 in all_nodes and n2 in all_nodes:
                                x1, y1, z1, m1 = all_nodes[n1]
                                x2, y2, z2, m2 = all_nodes[n2]
                                if None not in (x1, y1, z1, x2, y2, z2):
                                    dist = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2)
                                    if dist < 1e-4:
                                        report("warning", f"{where}|zerolen", f"[{vname}] {where} zero-length beam between '{n1}' and '{n2}' (both nodes at the same position)")
                                min_m = max(min(m1, m2), 0.05)
                                if row_spring < 0:
                                    errors.append(f"[{vname}] {where} negative beamSpring={row_spring} on ({n1}-{n2})")
                                else:
                                    ratio = (1.0 / 2000.0) * math.sqrt(2.0 * row_spring / min_m)
                                    max_omega_ratio = max(max_omega_ratio, ratio)
                                    # 2.2 corresponds to beamSpring/nodeWeight near 10 million. In official content (game
                                    # 0.40.6.0) the 99.9th percentile is about 3.9 million and the maximum about 50 million,
                                    # so this only points at outliers worth a second look.
                                    if ratio >= 2.2:
                                        report("warning", "stiff", f"[{vname}] {where} very stiff beam for its node mass ('{n1}'-'{n2}'): beamSpring={row_spring}, lighter node={min_m} kg (ratio {row_spring / min_m:,.0f}; rare in official content, not an official limit)")
                                all_beam_pairs.append((n1, n2, row_spring, b_damp, pkey))
                    if active_deform_ratio not in ("", None, 0):
                        # The docs call the check CPU-expensive and ask to use it only where needed. 116 official parts
                        # leave it set (game 0.40.6.0), so a warning.
                        warnings.append(f"[{vname}] {where} LEAKED deformationTriggerRatio={active_deform_ratio} at end of beams (reset it to \"\" after the beams that need it)")

                    t_optional = False
                    for row in _table_rows(pobj, "triangles", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, dict) and "optional" in row:
                            t_optional = bool(row["optional"])
                        elif isinstance(row, list) and len(row) >= 3 and not t_optional:
                            for nid in row[:3]:
                                need_node(nid, "triangle missing node")

                    for row in _table_rows(pobj, "hydros", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, list) and len(row) >= 2:
                            for nid in row[:2]:
                                need_node(nid, "hydro missing node")

                    tb_optional = False
                    for row in _table_rows(pobj, "torsionbars", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, dict) and "optional" in row:
                            tb_optional = bool(row["optional"])
                        elif isinstance(row, list) and len(row) >= 4:
                            nids = [str(x) for x in row[:4]]
                            for nid in nids:
                                if not (tb_optional or any(isinstance(c, dict) and c.get("optional") for c in row[4:])):
                                    need_node(nid, "torsionbar missing node")
                            if all(nid in all_nodes for nid in nids):
                                pts = [all_nodes[n][:3] for n in nids]
                                if all(None not in p for p in pts):
                                    p1, p2, p3, _p4 = pts
                                    ax = (p3[0] - p2[0], p3[1] - p2[1], p3[2] - p2[2])
                                    v1 = (p1[0] - p2[0], p1[1] - p2[1], p1[2] - p2[2])
                                    la = math.sqrt(sum(c * c for c in ax))
                                    l1 = math.sqrt(sum(c * c for c in v1))
                                    if la > 1e-4 and l1 > 1e-4:
                                        cos_a = abs(sum(a * b for a, b in zip(ax, v1)) / (la * l1))
                                        ang = math.degrees(math.acos(min(1.0, cos_a)))
                                        if ang < 45.0:
                                            weak_levers += 1
                                            if not index_has_names:
                                                report("warning", f"{where}|tbangle", f"[{vname}] {where} torsionbar {nids} lever angle={ang:.1f}deg (aim near 90deg)")

                    rails_raw = pobj.get("rails")
                    rails_dict: dict = {}
                    if rails_raw is not None:
                        if isinstance(rails_raw, dict):
                            rails_dict = rails_raw
                        else:
                            errors.append(f"[{vname}] {where} 'rails' must be a JSON object (got {type(rails_raw).__name__})")
                    for rname, robj in rails_dict.items():
                        if not isinstance(robj, dict):
                            errors.append(f"[{vname}] {where} rail '{rname}' must be a JSON object")
                            continue
                        rlinks = robj.get("links:", [])
                        if not isinstance(rlinks, list):
                            errors.append(f"[{vname}] {where} rail '{rname}' links: must be a list")
                            continue
                        for nid in rlinks:
                            need_node(nid, f"rail '{rname}' missing node")
                    for row in _table_rows(pobj, "slidenodes", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, list) and len(row) >= 2:
                            need_node(row[0], "slidenode missing node")
                            # Rail names are not in the index, so an official archive cannot be checked.
                            if all_rails and str(row[1]) not in all_rails and not str(row[1]).startswith("$") and not official:
                                report("warning", f"{where}|rail", f"[{vname}] {where} slidenode references rail '{row[1]}', which no part of this mod defines")

                    # RefNodes axis polarity (-Y forward => back:+Y, left:+X, up:+Z)
                    for row in _table_rows(pobj, "refNodes", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, list) and len(row) >= 4:
                            rids = [str(x) for x in row[:4]]
                            for nid in rids:
                                need_node(nid, "refNode missing")
                            if all(nid in all_nodes for nid in rids):
                                pts = [all_nodes[n][:3] for n in rids]
                                if all(None not in p for p in pts):
                                    pr, pb, pl, pu = pts
                                    lvl = errors if not index_has_names else warnings
                                    if pb[1] <= pr[1]:
                                        lvl.append(f"[{vname}] refNodes back: node '{rids[1]}' is not at +Y behind ref: '{rids[0]}'")
                                    if pl[0] <= pr[0]:
                                        lvl.append(f"[{vname}] refNodes left: node '{rids[2]}' is not at +X left of ref: '{rids[0]}'")
                                    if pu[2] <= pr[2]:
                                        lvl.append(f"[{vname}] refNodes up: node '{rids[3]}' is not at +Z above ref: '{rids[0]}'")

                    for row in _table_rows(pobj, "flexbodies", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, list) and len(row) >= 2:
                            mname = str(row[0])
                            need_mesh(f"{where}|mesh", mname, f"{where} flexbody mesh")
                            for grp in (row[1] if isinstance(row[1], list) else [row[1]]):
                                if grp and isinstance(grp, str) and not grp.startswith("$") and grp not in known_groups \
                                        and not defined_elsewhere("groups", grp):
                                    if not strict:  # base vehicle unknown: counted, not listed one by one
                                        unchecked += 1
                                        continue
                                    report("warning", f"{where}|group", f"[{vname}] {where} flexbody '{mname}' uses node group '{grp}', which no part defines (the mesh will not follow those nodes)")

                    for row in _table_rows(pobj, "props", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, list) and len(row) >= 5:
                            mname = str(row[1])
                            if mname not in ("SPOTLIGHT", "POINTLIGHT"):
                                need_mesh(f"{where}|mesh", mname, f"{where} prop mesh")
                            for nid in row[2:5]:
                                need_node(nid, f"prop '{mname}' missing ref node")

                    gm_raw = pobj.get("glowMap")
                    if gm_raw is not None:
                        if not isinstance(gm_raw, dict):
                            errors.append(f"[{vname}] {where} 'glowMap' must be a JSON object (got {type(gm_raw).__name__})")
                        else:
                            for gm_key, gm_obj in gm_raw.items():
                                if not isinstance(gm_obj, dict):
                                    continue
                                for state in ("off", "on", "on_intense"):
                                    mref = gm_obj.get(state)
                                    if mref and isinstance(mref, str) and mref != "invis" and not mref.startswith("$") \
                                            and not mat_known(mref) and not defined_elsewhere("materials", mref):
                                        soft_ref(f"{where}|glow", f"[{vname}] {where} glowMap '{gm_key}' state '{state}' references missing material '{mref}'")

                    for ename, used_in in beamgraph.jbeam_electrics_uses(pobj) if known_electrics else []:
                        if ename not in game_electrics and ename not in mod_electrics:
                            close = difflib.get_close_matches(ename, known_electrics, n=3, cutoff=0.75)
                            hint = f"Closest known: {', '.join(repr(c) for c in close)}. " if close else ""
                            report("warning", f"{where}|electrics", f"[{vname}] {where} {used_in} reads electrics value '{ename}', which neither the game's vehicle Lua, official JBeam nor this mod's Lua or JBeam names. {hint}A value can also be created at run time, so check the spelling by hand")

                    trig_ids = set()
                    for row in _table_rows(pobj, "triggers2", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, list) and len(row) >= 10:
                            trig_ids.add(str(row[0]))
                            for nid in row[1:4]:
                                need_node(nid, f"triggers2 '{row[0]}' missing ref node")
                            opts = row[10] if len(row) >= 11 and isinstance(row[10], dict) else {}
                            tmesh = opts.get("mesh")
                            if tmesh:
                                for tm in (tmesh if isinstance(tmesh, list) else [tmesh]):
                                    need_mesh(f"{where}|mesh", str(tm), f"{where} triggers2 '{row[0]}' mesh")
                    for row in _table_rows(pobj, "triggerEventLinks2", vname, fname, pkey, errors, report_bad=True):
                        if isinstance(row, list) and len(row) >= 3:
                            if trig_ids and str(row[0]) not in trig_ids:
                                ref_issue(f"{where}|trig", f"[{vname}] {where} triggerEventLinks2 references missing trigger '{row[0]}'")

                    for row in _table_rows(pobj, "pressureWheels", vname, fname, pkey, errors):
                        if isinstance(row, list) and len(row) >= 8:
                            for col_idx in (3, 4, 6):
                                if row[col_idx] in (None, "", 9999):
                                    continue
                                need_node(row[col_idx], f"pressureWheel '{row[0]}' missing node")

                metrics["beam_count"] = beam_count
                metrics["max_cfl_stability_ratio"] = round(max_omega_ratio, 3)

                # Powertrain links. A device may take its input from a part that is not always fitted, so a missing
                # input is only an error for a self-contained vehicle checked without the index.
                # With the index, the devices of the base vehicle and of vehicles/common are known as well. Official parts
                # also name inputs that their own vehicle never defines, so with the index it stays a warning.
                pt_scope = "this mod" + ((f", '{vname}'" if idx_base else "") + " or vehicles/common" if index_has_names else "")
                for dname, (_dtype, inp, _idx, extra) in powertrain_devices.items():
                    if inp != "dummy" and inp not in powertrain_devices and inp not in ext["devices"]:
                        report("error" if (is_vehicle and not index_has_names) else "warning", "pt-input",
                               f"[{vname}] Powertrain device '{dname}' points to inputName '{inp}', which no part of {pt_scope} defines")
                    cw = extra.get("connectedWheel")
                    if cw and all_wheels and cw not in all_wheels:
                        report("error" if (is_vehicle and not index_has_names) else "warning", "pt-wheel",
                               f"[{vname}] Powertrain shaft '{dname}' connectedWheel '{cw}' does not match any pressureWheel in this mod {sorted(all_wheels)}")
                metrics["powertrain_devices"] = len(powertrain_devices)
                metrics["pressure_wheels"] = sorted(all_wheels)

                # .pc configs
                unknown_pc_parts = 0
                unknown_pc_names: set[str] = set()
                for pc_file in sorted(veh_dir.glob("*.pc")):
                    try:
                        pc = _load_sloppy(pc_file)
                        if not isinstance(pc, dict):
                            errors.append(f"[{vname}] Invalid {pc_file.name}: root must be a JSON object (got {type(pc).__name__})")
                            continue
                        pc_vars = pc.get("vars", {})
                        if not isinstance(pc_vars, dict):
                            errors.append(f"[{vname}] {pc_file.name} 'vars' must be a JSON object")
                            pc_vars = {}
                        pc_fuel = pc_vars.get("$fuel")
                        if max_fuel_capacity > 0 and isinstance(pc_fuel, (int, float)) and not isinstance(pc_fuel, bool) and float(pc_fuel) > max_fuel_capacity:
                            warnings.append(f"[{vname}] {pc_file.name} sets $fuel={pc_fuel} > fuelCapacity={max_fuel_capacity} (not a game rule; check the tank the variable feeds, $fuel can also drive battery capacity)")
                        if pc.get("format") != 2:
                            report("warning", "pc-format", f"[{vname}] {pc_file.name} is not format 2")
                        pc_parts = pc.get("parts", {})
                        if not isinstance(pc_parts, dict):
                            errors.append(f"[{vname}] {pc_file.name} 'parts' must be a JSON object")
                            pc_parts = {}
                        for skey, pval in pc_parts.items():
                            if pval and isinstance(pval, str) and pval != "none" and pval not in known_parts \
                                    and not defined_elsewhere("parts", pval):
                                unknown_pc_parts += 1
                                unknown_pc_names.add(pval)
                    except Exception as exc:
                        errors.append(f"[{vname}] Invalid {pc_file.name}: {exc}")
                if unknown_pc_parts:
                    sample = ", ".join(f"'{n}'" for n in sorted(unknown_pc_names)[:5])
                    where_txt = "this mod, its base vehicle or vehicles/common" if index_has_names else "this mod (normal when they come from the base game; build the index to check them)"
                    hint = "No official vehicle defines them" if game_names is not None else "Official configs also use parts from other vehicle folders, so check the names by hand"
                    warnings.append(f"[{vname}] .pc configs equip {len(unknown_pc_names)} part name(s) not defined in {where_txt}, e.g. {sample}. {hint}.")
                if unread_meshes and not official:
                    sample = ", ".join(f"'{n}'" for n in sorted(unread_meshes)[:5])
                    warnings.append(f"[{vname}] {len(unread_meshes)} mesh name(s) used by flexbodies/props are not in {mesh_scope}, e.g. {sample}. They could not be checked: {' and '.join(unread)} ship(s) cached meshes (.cdae without a .dae) that could not be read. A misspelt mesh simply does not appear in game.")
                if unread_meshes:
                    metrics["meshes_unverified"] = metrics.get("meshes_unverified", 0) + len(unread_meshes)
                if unknown_meshes:
                    sample = ", ".join(f"'{n}'" for n in sorted(unknown_meshes)[:5])
                    warnings.append(f"[{vname}] {len(unknown_meshes)} mesh name(s) used by flexbodies/props are not in this mod's .dae files, e.g. {sample}. They may come from vehicles/common or the base vehicle. Run `python scripts/beamgraph.py extract` so the linter can look them up; a misspelt mesh simply does not appear in game.")
                if weak_levers and index_has_names:
                    warnings.append(f"[{vname}] {weak_levers} torsionbar(s) have a lever angle under 45 degrees (the docs advise near 90; official vehicles contain some too)")

                for inter_file in sorted(veh_dir.glob("*.interaction.json")):
                    try:
                        idata = _load_sloppy(inter_file)
                        if not isinstance(idata, dict):
                            errors.append(f"[{vname}] Invalid {inter_file.name}: root must be a JSON object (got {type(idata).__name__})")
                            continue
                        for akey, aobj in idata.items():
                            if isinstance(aobj, dict):
                                ctx = aobj.get("ctx", "vlua")
                                if ctx not in ("vlua", "tlua", "bvlua", "elua"):
                                    errors.append(f"[{vname}] {inter_file.name}:{akey} invalid ctx '{ctx}'")
                    except Exception as exc:
                        errors.append(f"[{vname}] Invalid {inter_file.name}: {exc}")

                for lua_file in sorted((veh_dir / "lua").rglob("*.lua")) if (veh_dir / "lua").exists() else []:
                    ltext = lua_file.read_text(encoding="utf-8", errors="ignore")
                    if "updateFixedStep" in ltext and ".." in ltext:
                        warnings.append(f"[{vname}] {lua_file.name} uses string concatenation alongside updateFixedStep (check for 2000Hz allocs)")

                for (level, bucket), (n, sample_msg) in suppressed.items():
                    (errors if level == "error" else warnings).append(
                        f"[{vname}] {bucket.replace('|', ' ')}: {n} {SUMMARY_TAIL}")
                    suppressed_out.append({"level": level, "count": n, "sample": sample_msg})
                if unchecked:
                    warnings.append(f"[{vname}] {unchecked} reference(s) are not defined inside this mod. That is normal for a part that adds to an existing vehicle, but they could not be verified: run `python scripts/beamgraph.py extract` once so the linter can check them against the base vehicle.")

        # ------------------------------------------------------------------
        # LEVEL MOD AUDIT
        # ------------------------------------------------------------------
        lvl_base = work_root / "levels"
        if lvl_base.exists() and lvl_base.is_dir():
            for lvl_dir in sorted(p for p in lvl_base.iterdir() if p.is_dir()):
                lname = lvl_dir.name
                # Forest item types the level defines (TSForestItemData), for the forest4 type check below
                forest_types: set[str] = set()
                for fj in lvl_dir.rglob("*.json"):
                    if fj.name.endswith(".forest4.json") or fj.name == "items.level.json":
                        continue
                    try:
                        txt = fj.read_text(encoding="utf-8", errors="replace")
                        if "forestitemdata" not in txt.lower():
                            continue
                        try:
                            fdoc = _load_sloppy(fj)
                        except Exception:
                            fdoc = None
                        if isinstance(fdoc, dict):
                            forest_types |= {k.lower() for k, v in fdoc.items() if isinstance(v, dict) and "forestitemdata" in str(v.get("class", "")).lower()}
                        for fl in txt.splitlines():
                            if "forestitemdata" in fl.lower() and fl.strip().startswith("{"):
                                try:
                                    fo = json.loads(fl)
                                    if isinstance(fo, dict) and fo.get("name"):
                                        forest_types.add(str(fo["name"]).lower())
                                except Exception:
                                    pass
                    except Exception:
                        continue
                undefined_forest: dict[str, int] = {}
                for ld_file in list(lvl_dir.rglob("items.level.json")) + list(lvl_dir.rglob("*.forest4.json")):
                    raw = ld_file.read_text(encoding="utf-8").strip()
                    if raw.startswith("["):
                        errors.append(f"[{lname}] {ld_file.name} is wrapped in a JSON array [...] — MUST be line-delimited JSON!")
                        continue
                    for lno, line in enumerate(raw.splitlines(), 1):
                        s = line.strip()
                        if not s:
                            continue
                        try:
                            obj = json.loads(s)
                            if not isinstance(obj, dict):
                                errors.append(f"[{lname}] {ld_file.name}:{lno} line must be a JSON object (got {type(obj).__name__})")
                                continue
                            cls = obj.get("class")
                            if ld_file.name == "items.level.json":
                                oname = obj.get("name") or cls
                                if not obj.get("__parent") and not (cls == "SimGroup" and obj.get("name") == "MissionGroup"):
                                    warnings.append(f"[{lname}] {ld_file.relative_to(lvl_dir).as_posix()}:{lno} '{oname}' has no __parent; the game creates it but logs an error. Name the group it belongs to.")
                                if cls == "SimGroup" and obj.get("name") and not (ld_file.parent / obj["name"] / "items.level.json").exists():
                                    warnings.append(f"[{lname}] SimGroup '{obj['name']}' in {ld_file.relative_to(lvl_dir).as_posix()} has no {obj['name']}/items.level.json next to it; the game logs 'Path not found' for it. Harmless for a group that is meant to start empty.")
                                if cls == "SpawnSphere" and not obj.get("dataBlock"):
                                    warnings.append(f"[{lname}] SpawnSphere '{oname}' has no dataBlock; the game logs 'no datablock on shape'. Official levels use \"dataBlock\":\"SpawnSphereMarker\".")
                            elif obj.get("type") and str(obj["type"]).lower() not in forest_types:
                                undefined_forest[obj["type"]] = undefined_forest.get(obj["type"], 0) + 1
                            if ld_file.name == "items.level.json" and cls == "MeshRoad":
                                mnodes = obj.get("nodes", [])
                                if not isinstance(mnodes, list):
                                    errors.append(f"[{lname}] MeshRoad '{obj.get('name')}' nodes must be a list")
                                else:
                                    for nd in mnodes:
                                        if not isinstance(nd, list) or len(nd) != 8:
                                            errors.append(f"[{lname}] MeshRoad '{obj.get('name')}' node has {len(nd) if isinstance(nd, list) else type(nd).__name__} (expected 8-value list)")
                        except Exception as exc:
                            errors.append(f"[{lname}] Invalid JSON at {ld_file.name}:{lno}: {exc}")

                for ftype, n in sorted(undefined_forest.items()):
                    warnings.append(f"[{lname}] forest type '{ftype}' ({n} instance(s)) is not defined as a TSForestItemData in this level (usually art/forest/managedItemData.json); the game skips those instances.")
                for jextra in list(lvl_dir.rglob("*.sites.json")) + list(lvl_dir.rglob("signals.json")) + list(lvl_dir.rglob("managedDecalData.json")) + list(lvl_dir.rglob("*.decals.json")):
                    try:
                        json.loads(jextra.read_text(encoding="utf-8"))
                    except Exception as exc:
                        errors.append(f"[{lname}] Invalid JSON in {jextra.name}: {exc}")
                for legacy_dec in lvl_dir.rglob("*.decals"):
                    warnings.append(f"[{lname}] Deprecated binary decal file found: {legacy_dec.name} (resave to *.decals.json)")

        # An official archive has the same paths as the game by definition, so the overwrite check is for mods only.
        lint_content.run_all(work_root, top_entries, set() if official else official_paths, _load_sloppy, errors, warnings)
        if elsewhere:
            metrics["resolved_elsewhere"] = elsewhere
        return {"errors": _dedupe(errors), "warnings": _dedupe(warnings), "metrics": metrics, "suppressed": suppressed_out}
    finally:
        if tmp_dir is not None:
            tmp_dir.cleanup()


def main() -> None:
    args = sys.argv[1:]
    ref = None
    if "--ref" in args:
        i = args.index("--ref")
        ref = Path(args[i + 1]).expanduser()
        del args[i:i + 2]
    elif "--no-ref" not in args and (beamgraph.DEFAULT_REF / "manifest.json").exists():
        ref = beamgraph.DEFAULT_REF
    args = [a for a in args if a != "--no-ref"]
    if not args:
        print("Usage: python scripts/lint_mod.py <path-to-mod-folder-or-zip> [--ref <index folder>] [--no-ref]")
        sys.exit(1)
    res = lint_mod(Path(args[0]).expanduser().resolve(), ref=ref)
    print(json.dumps(res, indent=2))
    if res["errors"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
