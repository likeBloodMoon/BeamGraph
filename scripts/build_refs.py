#!/usr/bin/env python3
"""
BeamGraph Local Reference Generator (v1.8.0-beta)
Scans a user's local BeamNG.drive installation to build offline Obsidian & AI
grounding notes inside `_ref/` without redistributing copyrighted game files.

Indexes:
  1. Vehicle Lua modules (`lua/vehicle/*.lua`)
  2. Powertrain device modules (`lua/vehicle/powertrain/*.lua`)
  3. Surface groundmodels (`gameengine.zip -> art/groundmodels.json`)
  4. Common slots2 light bulb parts (`content/vehicles/common.zip`)

Usage:
    python scripts/build_refs.py
    python scripts/build_refs.py "C:/Program Files (x86)/Steam/steamapps/common/BeamNG.drive"
"""

import json
import os
import re
import sys
import zipfile
from pathlib import Path


def sanitize_filename(name: str) -> str:
    return re.sub(r'[<>:"/\\|?*]', "_", name).strip()


def strip_json_comments(text: str) -> str:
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
    return re.sub(r",(\s*[}\]])", r"\1", "".join(out))


def detect_beamng_install() -> Path | None:
    candidates = [
        Path("C:/Program Files (x86)/Steam/steamapps/common/BeamNG.drive"),
        Path("C:/Program Files/Steam/steamapps/common/BeamNG.drive"),
        Path("D:/SteamLibrary/steamapps/common/BeamNG.drive"),
        Path("E:/SteamLibrary/steamapps/common/BeamNG.drive"),
        Path.home() / ".local/share/Steam/steamapps/common/BeamNG.drive",
        Path.home() / ".steam/steam/steamapps/common/BeamNG.drive",
    ]
    for path in candidates:
        if path.exists() and (path / "lua").exists():
            return path
    try:  # Steam registry + libraryfolders.vdf lookup (finds custom Steam library locations)
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import beamgraph
        return beamgraph.detect_install()
    except Exception:
        return None


def detect_user_folder() -> Path | None:
    if os.name == "nt":
        local_app = os.environ.get("LOCALAPPDATA")
        if local_app:
            ini = Path(local_app) / "BeamNG" / "BeamNG.drive.ini"
            if ini.exists():
                m = re.search(r"(?m)^\s*userFolder\s*=\s*(.+)$", ini.read_text(encoding="utf-8", errors="ignore"))
                if m:
                    custom = Path(m.group(1).strip().strip('"'))
                    if custom.exists():
                        return custom
            default_win = Path(local_app) / "BeamNG" / "BeamNG.drive" / "current"
            if default_win.exists():
                return default_win
    else:
        default_linux = Path.home() / ".local/share/BeamNG/BeamNG.drive/current"
        if default_linux.exists():
            return default_linux
    return None


def build_lua_module_index(beamng_dir: Path, out_dir: Path) -> tuple[int, int]:
    vlua_dir = beamng_dir / "lua" / "vehicle"
    if not vlua_dir.exists():
        print(f"[!] Could not find {vlua_dir}")
        return 0, 0

    vlua_target = out_dir / "vlua_modules"
    pt_target = out_dir / "powertrain_devices"
    vlua_target.mkdir(parents=True, exist_ok=True)
    pt_target.mkdir(parents=True, exist_ok=True)

    vlua_notes: list[str] = []
    pt_notes: list[str] = []

    for lua_file in sorted(vlua_dir.rglob("*.lua")):
        rel = lua_file.relative_to(vlua_dir)
        is_powertrain = len(rel.parts) >= 2 and rel.parts[0] == "powertrain"
        mod_name = rel.with_suffix("").as_posix().replace("/", ".")
        prefix = "powertrain" if is_powertrain else "vlua"
        safe_title = sanitize_filename(f"{prefix} - {mod_name}")

        funcs: list[str] = []
        try:
            text = lua_file.read_text(encoding="utf-8", errors="ignore")
            funcs = sorted(set(re.findall(r"^(?:local\s+)?function\s+M\.([a-zA-Z0-9_]+)", text, re.M)))
        except OSError:
            pass

        func_list = "\n".join(f"- `M.{fn}()`" for fn in funcs) if funcs else "- *(Internal or dynamic module)*"
        parent_link = "[[Powertrain Architecture]]" if is_powertrain else "[[Vehicle Lua (vlua) & Electrics]]"
        note = f"""---
type: auto-ref
system: {"jbeam" if is_powertrain else "lua"}
source: lua/vehicle/{rel.as_posix()}
connects_from:
  - "{parent_link}"
---

# {safe_title}

Auto-indexed from local BeamNG install: `lua/vehicle/{rel.as_posix()}`

## Exported Module Functions
{func_list}
"""
        dest = pt_target if is_powertrain else vlua_target
        (dest / f"{safe_title}.md").write_text(note, encoding="utf-8")
        if is_powertrain:
            pt_notes.append(safe_title)
        else:
            vlua_notes.append(safe_title)

    (out_dir / "00 - Local vlua Index.md").write_text(
        "---\ntype: auto-ref-index\nsystem: lua\n---\n\n# Local Vehicle Lua Module Index\n\n"
        + "\n".join(f"- [[{m}]]" for m in vlua_notes)
        + "\n",
        encoding="utf-8",
    )
    (out_dir / "00 - Local Powertrain Index.md").write_text(
        "---\ntype: auto-ref-index\nsystem: jbeam\n---\n\n# Local Powertrain Device Index\n\n"
        + "\n".join(f"- [[{m}]]" for m in pt_notes)
        + "\n",
        encoding="utf-8",
    )
    return len(vlua_notes), len(pt_notes)


def build_groundmodels_index(beamng_dir: Path, out_dir: Path) -> int:
    raw_text = None
    unpacked_gm = beamng_dir / "art" / "groundmodels.json"
    gameengine_zip = beamng_dir / "gameengine.zip"

    if unpacked_gm.exists():
        raw_text = unpacked_gm.read_text(encoding="utf-8", errors="ignore")
    elif gameengine_zip.exists():
        try:
            with zipfile.ZipFile(gameengine_zip, "r") as zf:
                for candidate in ("art/groundmodels.json", "core/art/groundmodels.json"):
                    if candidate in zf.namelist():
                        raw_text = zf.read(candidate).decode("utf-8", errors="ignore")
                        break
        except zipfile.BadZipFile:
            print(f"[!] Could not read {gameengine_zip}")

    if not raw_text:
        print("[!] groundmodels.json not found in local install.")
        return 0

    try:
        data = json.loads(strip_json_comments(raw_text))
    except json.JSONDecodeError as exc:
        print(f"[!] Failed to parse groundmodels.json: {exc}")
        return 0

    gm_dir = out_dir / "groundmodels"
    gm_dir.mkdir(parents=True, exist_ok=True)
    gm_notes: list[str] = []

    for gm_name, props in sorted(data.items()):
        if not isinstance(props, dict):
            continue
        safe_title = sanitize_filename(f"Groundmodel - {gm_name}")
        aliases = props.get("aliases", [])
        alias_str = ", ".join(f"`{a}`" for a in aliases) if aliases else "*None*"
        keys = ", ".join(f"`{k}`" for k in sorted(props.keys()) if k != "aliases")

        note = f"""---
type: auto-ref
system: levels
source: art/groundmodels.json
connects_from:
  - "[[Terrain Materials & Groundmodels]]"
---

# {safe_title}

- **Groundmodel Key:** `{gm_name}`
- **Aliases:** {alias_str}
- **Defined Physics Properties:** {keys}
"""
        (gm_dir / f"{safe_title}.md").write_text(note, encoding="utf-8")
        gm_notes.append(safe_title)

    (out_dir / "00 - Local Groundmodels Index.md").write_text(
        "---\ntype: auto-ref-index\nsystem: levels\n---\n\n# Local Groundmodels Index\n\n"
        + "\n".join(f"- [[{g}]]" for g in gm_notes)
        + "\n",
        encoding="utf-8",
    )
    return len(gm_notes)


def build_common_bulbs_index(beamng_dir: Path, out_dir: Path) -> int:
    common_zip = beamng_dir / "content" / "vehicles" / "common.zip"
    if not common_zip.exists():
        return 0

    bulbs: list[tuple[str, str, str]] = []
    try:
        with zipfile.ZipFile(common_zip, "r") as zf:
            for member in sorted(zf.namelist()):
                low = member.lower()
                if low.endswith(".jbeam") and ("bulb" in low or "light" in low):
                    text = zf.read(member).decode("utf-8", errors="ignore")
                    # Lightweight top-level part key + slotType extraction without dumping vanilla files
                    for m in re.finditer(r'"([A-Za-z0-9_]+)"\s*:\s*\{[^\{\}]*?"slotType"\s*:\s*"([^"]+)"', text, re.S):
                        part_key, slot_type = m.group(1), m.group(2)
                        if "bulb" in part_key.lower() or "bulb" in slot_type.lower() or "light" in slot_type.lower():
                            bulbs.append((part_key, slot_type, member))
    except zipfile.BadZipFile:
        return 0

    if not bulbs:
        return 0

    rows = [
        "---",
        "type: auto-ref-index",
        "system: materials",
        "source: content/vehicles/common.zip",
        "connects_from:",
        '  - "[[GlowMaps & Vehicle Lighting]]"',
        "---",
        "",
        "# Local Common Light & Bulb Parts (`slots2`)",
        "",
        "| Part Key | `slotType` | Archive Path |",
        "| :--- | :--- | :--- |",
    ]
    for part_key, slot_type, member in sorted(set(bulbs)):
        rows.append(f"| `{part_key}` | `{slot_type}` | `{member}` |")

    (out_dir / "00 - Local Common Bulbs Index.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return len(set(bulbs))



def build_interactions_and_audio_index(beamng_dir: Path, out_dir: Path) -> tuple[int, int]:
    common_zip = beamng_dir / "content" / "vehicles" / "common.zip"
    if not common_zip.exists():
        return 0, 0
    actions: list[tuple[str, str, str]] = []
    samples: set[str] = set()
    try:
        with zipfile.ZipFile(common_zip, "r") as zf:
            for member in sorted(zf.namelist()):
                low = member.lower()
                if low.endswith(".interaction.json"):
                    try:
                        data = json.loads(strip_json_comments(zf.read(member).decode("utf-8", errors="ignore")))
                        for act_id, act_obj in data.items():
                            if isinstance(act_obj, dict):
                                actions.append((act_id, str(act_obj.get("ctx", "vlua")), member))
                    except Exception:
                        pass
                elif low.endswith(".jbeam"):
                    txt = zf.read(member).decode("utf-8", errors="ignore")
                    for m in re.finditer(r'"sampleName"\s*:\s*"([^"]+)"', txt):
                        samples.add(m.group(1))
    except zipfile.BadZipFile:
        return 0, 0

    if actions:
        lines = [
            "---",
            "type: auto-ref-index",
            "system: lua",
            "source: content/vehicles/common.zip",
            "connects_from:",
            '  - "[[Triggers2 & Interaction Maps]]"',
            "---",
            "",
            "# Local Common Interaction Actions (`*.interaction.json`)",
            "",
            "| Action ID | Context (`ctx`) | Archive Path |",
            "| :--- | :--- | :--- |",
        ] + [f"| `{a}` | `{c}` | `{m}` |" for a, c, m in sorted(set(actions))]
        (out_dir / "00 - Local Common Interactions Index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    if samples:
        s_lines = [
            "---",
            "type: auto-ref-index",
            "system: jbeam",
            "source: content/vehicles/common.zip",
            "connects_from:",
            '  - "[[Engine & Exhaust Audio (soundConfig)]]"',
            "---",
            "",
            "# Local Common Audio Samples (`sampleName`)",
            "",
        ] + [f"- `{s}`" for s in sorted(samples)]
        (out_dir / "00 - Local Audio Samples Index.md").write_text("\n".join(s_lines) + "\n", encoding="utf-8")

    return len(set(actions)), len(samples)



def build_skia_and_occupants_index(beamng_dir: Path, out_dir: Path) -> tuple[int, int]:
    common_zip = beamng_dir / "content" / "vehicles" / "common.zip"
    if not common_zip.exists():
        return 0, 0

    plates: list[tuple[str, str, str]] = []
    occ_vars: set[str] = set()
    try:
        with zipfile.ZipFile(common_zip, "r") as zf:
            for member in sorted(zf.namelist()):
                low = member.lower()
                if low.endswith(".sktemplate.json"):
                    try:
                        data = json.loads(strip_json_comments(zf.read(member).decode("utf-8", errors="ignore")))
                        fmts = ", ".join(sorted(data.get("format", {}).keys()))
                        plates.append((str(data.get("name", Path(member).stem)), fmts or "custom", member))
                    except Exception:
                        pass
                elif low.endswith(".jbeam") and "occupant" in low:
                    txt = zf.read(member).decode("utf-8", errors="ignore")
                    for m in re.finditer(r'"(\$[A-Za-z0-9_]+)"', txt):
                        occ_vars.add(m.group(1))
    except zipfile.BadZipFile:
        return 0, 0

    if plates:
        lines = [
            "---",
            "type: auto-ref-index",
            "system: materials",
            "source: content/vehicles/common.zip",
            "connects_from:",
            '  - "[[Skins, Dynamic Decals & License Plates]]"',
            "---",
            "",
            "# Local Skia License Plate Templates (`*.sktemplate.json`)",
            "",
            "| Template Name | Formats | Archive Path |",
            "| :--- | :--- | :--- |",
        ] + [f"| `{n}` | `{f}` | `{m}` |" for n, f, m in sorted(set(plates))]
        (out_dir / "00 - Local Skia Plates Index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    if occ_vars:
        o_lines = [
            "---",
            "type: auto-ref-index",
            "system: jbeam",
            "source: content/vehicles/common.zip",
            "connects_from:",
            '  - "[[Occupant Slots & Split-Screen]]"',
            "---",
            "",
            "# Local Occupant Slot Variables (`occupant*.jbeam`)",
            "",
        ] + [f"- `{v}`" for v in sorted(occ_vars)]
        (out_dir / "00 - Local Occupant Variables Index.md").write_text("\n".join(o_lines) + "\n", encoding="utf-8")

    return len(set(plates)), len(occ_vars)


def main() -> None:
    if len(sys.argv) >= 2:
        beamng_dir = Path(sys.argv[1]).expanduser().resolve()
    else:
        beamng_dir = detect_beamng_install()
        if not beamng_dir:
            print('Could not auto-detect BeamNG.drive. Pass path explicitly:')
            print('  python scripts/build_refs.py "C:/Program Files (x86)/Steam/steamapps/common/BeamNG.drive"')
            sys.exit(1)

    if not beamng_dir.exists():
        print(f"[!] Path does not exist: {beamng_dir}")
        sys.exit(1)

    user_folder = detect_user_folder()
    if user_folder:
        print(f"[i] Detected BeamNG User Folder: {user_folder}")

    vault_root = Path(__file__).resolve().parent.parent
    # BEAMGRAPH_REF_DIR lets tests write somewhere else than the real index folder
    ref_dir = Path(os.environ.get("BEAMGRAPH_REF_DIR") or vault_root / "_ref")
    ref_dir.mkdir(parents=True, exist_ok=True)

    vlua_n, pt_n = build_lua_module_index(beamng_dir, ref_dir)
    gm_n = build_groundmodels_index(beamng_dir, ref_dir)
    bulb_n = build_common_bulbs_index(beamng_dir, ref_dir)
    act_n, smp_n = build_interactions_and_audio_index(beamng_dir, ref_dir)
    plt_n, occ_n = build_skia_and_occupants_index(beamng_dir, ref_dir)
    print(f"[OK] Generated {vlua_n} vlua, {pt_n} powertrain, {gm_n} groundmodel, {bulb_n} bulb, {act_n} interaction, {smp_n} audio sample, {plt_n} Skia plate, and {occ_n} occupant var entries in {ref_dir}")


if __name__ == "__main__":
    main()
