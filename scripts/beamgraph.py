#!/usr/bin/env python3
"""
BeamGraph CLI — ground yourself (or your AI agent) on YOUR OWN BeamNG.drive install.

Nothing from the game is shipped with BeamGraph. This tool reads the vehicle archives of a
locally installed, licensed copy (strictly read-only) and writes a local index into `_ref/`
(git-ignored). Every value it reports carries the archive + file it came from and the game
version it was read from, so a claim can always be traced back to a file on disk.

Commands:
    extract        Index vehicles (parts, slots, node/beam counts, powertrain, configs, mesh names), level
                   statistics and electrics value names into _ref/
    query          Ask the index: summary / parts / slots / powertrain / part / config / meshes / nodes / find /
                   levels / electrics
    scaffold       Write a minimal add-on part for one slot of an indexed vehicle (into your mod folder)
    stats          Cross-vehicle statistics measured from the install (what vanilla really does)
    verify-rules   Test BeamGraph's own hard rules against those statistics
    lint-vanilla   Run scripts/lint_mod.py over official vehicles to find false positives
    doctor         Check that the install is found and the index is current (changes nothing)

Examples:
    python scripts/beamgraph.py extract
    python scripts/beamgraph.py extract --game "D:/SteamLibrary/steamapps/common/BeamNG.drive" --include-mods
    python scripts/beamgraph.py query covet
    python scripts/beamgraph.py query covet powertrain --config base
    python scripts/beamgraph.py query find --slot-type licenseplate_design_2_1
    python scripts/beamgraph.py query covet meshes door
    python scripts/beamgraph.py query covet nodes --near 0,1.3,0.4 --radius 0.4
    python scripts/beamgraph.py query levels
    python scripts/beamgraph.py query electrics signal
    python scripts/beamgraph.py scaffold covet covet_spoiler --name myname_wing --out my_mod
    python scripts/beamgraph.py verify-rules

Read-only guarantee: archives are opened with mode "r" only, no file is ever created, changed or
deleted inside the game or user folder, and `extract` refuses to write its output there.
"""

from __future__ import annotations

import argparse
import ast
import datetime as _dt
import difflib
import hashlib
import gzip
import html
import json
import math
import os
import re
import sys
import time
import zipfile
import zlib
from collections import Counter, defaultdict
from pathlib import Path

TOOL_VERSION = "1.9.0-beta"
VAULT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REF = VAULT_ROOT / "_ref"
STEAM_APP_ID = "284160"


# --------------------------------------------------------------------------------------
# Tolerant JBeam / SJSON parser
# --------------------------------------------------------------------------------------
# JBeam is "sloppy JSON": // and /* */ comments, optional or doubled commas, trailing commas.
# The strict json module is tried first (fast path); this tokenizer is the fallback.

_TOKEN = re.compile(
    r"""
    (?P<ws>[\s,]+)
  | (?P<lc>//[^\n]*)
  | (?P<bc>/\*.*?\*/)
  | (?P<str>"(?:\\.|[^"\\])*")
  | (?P<num>[-+]?(?:\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?))
  | (?P<punct>[{}\[\]:=])
  | (?P<word>[A-Za-z_$][\w$.\-]*)
  | (?P<bad>.)
    """,
    re.X | re.S,
)
_WORDS = {"true": True, "false": False, "null": None}


class JBeamError(ValueError):
    pass


def _tokens(text: str):
    out = []
    for m in _TOKEN.finditer(text):
        kind = m.lastgroup
        if kind in ("ws", "lc", "bc"):
            continue
        if kind == "bad":
            if m.group() in ("\ufeff", "\x00"):
                continue
            raise JBeamError(f"unexpected character {m.group()!r} at offset {m.start()}")
        out.append((kind, m.group()))
    return out


def _decode_str(raw: str) -> str:
    try:
        return json.loads(raw)
    except ValueError:
        return raw[1:-1].replace('\\"', '"').replace("\\\\", "\\")


def _number(raw: str):
    try:
        if re.fullmatch(r"[-+]?\d+", raw):
            return int(raw)
        return float(raw)
    except ValueError:
        return raw


def parse_sjson(text: str):
    """Tolerant JBeam/SJSON parser (comments, missing/doubled/trailing commas, '=' as separator)."""
    toks = _tokens(text)
    pos = 0
    n = len(toks)

    def value():
        nonlocal pos
        if pos >= n:
            raise JBeamError("unexpected end of file")
        kind, raw = toks[pos]
        pos += 1
        if kind == "str":
            return _decode_str(raw)
        if kind == "num":
            return _number(raw)
        if kind == "word":
            return _WORDS.get(raw, raw)
        if raw == "{":
            obj = {}
            while True:
                if pos >= n:
                    raise JBeamError("unterminated object")
                k_kind, k_raw = toks[pos]
                if k_raw == "}" and k_kind == "punct":
                    pos += 1
                    return obj
                pos += 1
                if k_kind == "str":
                    key = _decode_str(k_raw)
                elif k_kind in ("word", "num"):
                    key = k_raw
                else:
                    raise JBeamError(f"bad object key {k_raw!r}")
                if pos < n and toks[pos][0] == "punct" and toks[pos][1] in ":=":
                    pos += 1
                else:
                    raise JBeamError(f"missing ':' after key {key!r}")
                obj[key] = value()
        if raw == "[":
            arr = []
            while True:
                if pos >= n:
                    raise JBeamError("unterminated array")
                if toks[pos] == ("punct", "]"):
                    pos += 1
                    return arr
                arr.append(value())
        raise JBeamError(f"unexpected token {raw!r}")

    result = value()
    return result


def load_sjson(data: bytes):
    text = data.decode("utf-8", errors="replace")
    if text.startswith("\ufeff"):
        text = text[1:]
    try:
        return json.loads(text)
    except ValueError:
        return parse_sjson(text)


# --------------------------------------------------------------------------------------
# Install detection (read-only)
# --------------------------------------------------------------------------------------

def _is_windows(platform: str | None) -> bool:
    return (platform or ("windows" if os.name == "nt" else "posix")) == "windows"


def _windows_registry_steam() -> list[Path]:
    roots: list[Path] = []
    try:
        import winreg  # type: ignore
    except ImportError:
        return roots
    for hive, key, val in (
        (winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam", "SteamPath"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Valve\Steam", "InstallPath"),
    ):
        try:
            with winreg.OpenKey(hive, key) as k:
                roots.append(Path(winreg.QueryValueEx(k, val)[0]))
        except OSError:
            pass
    return roots


def _steam_roots(platform: str | None = None, home: Path | None = None, drives: list[str] | None = None) -> list[Path]:
    """Folders where a Steam client may live. platform, home and drives are for tests."""
    roots: list[Path] = []
    if _is_windows(platform):
        if platform is None:
            roots += _windows_registry_steam()
        if drives is None:
            drives = [f"{d}:/" for d in "CDEFGHIJKLMNOPQRSTUVWXYZ" if os.path.exists(f"{d}:/")]
        for drive in drives:
            base = Path(drive)
            roots += [base / "Steam", base / "SteamLibrary", base / "Program Files (x86)" / "Steam",
                      base / "Program Files" / "Steam", base / "Games" / "Steam", base / "Games" / "SteamLibrary"]
    else:
        home = home or Path.home()
        roots += [home / ".local/share/Steam", home / ".steam/steam", home / ".steam/root",
                  home / ".var/app/com.valvesoftware.Steam/.local/share/Steam",
                  home / "snap/steam/common/.local/share/Steam",
                  home / "Library/Application Support/Steam"]
    return roots


def _steam_libraries(root: Path) -> list[Path]:
    """The Steam root plus every library folder its libraryfolders.vdf lists."""
    libs = [root]
    for vdf in (root / "steamapps" / "libraryfolders.vdf", root / "config" / "libraryfolders.vdf"):
        try:
            text = vdf.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for m in re.finditer(r'"path"\s+"([^"]+)"', text):
            libs.append(Path(m.group(1).replace("\\\\", "/")))
    return libs


def is_game_dir(path: Path) -> bool:
    return (path / "content" / "vehicles").is_dir() or ((path / "lua").is_dir() and (path / "gameengine.zip").exists())


def detect_install(platform: str | None = None, home: Path | None = None, drives: list[str] | None = None,
                   env: dict | None = None) -> Path | None:
    """The game folder: BEAMNG_HOME (or BEAMNG_DIR) if set, else BeamNG.drive in any Steam library."""
    env = os.environ if env is None else env
    manual = env.get("BEAMNG_HOME") or env.get("BEAMNG_DIR")
    if manual and is_game_dir(Path(manual).expanduser()):
        return Path(manual).expanduser()
    seen = set()
    for root in _steam_roots(platform, home, drives):
        for lib in _steam_libraries(root):
            cand = lib / "steamapps" / "common" / "BeamNG.drive"
            if cand in seen:
                continue
            seen.add(cand)
            if is_game_dir(cand):
                return cand
    return None


def _user_folder_from_ini(ini: Path) -> Path | None:
    """The userFolder key of BeamNG.drive.ini: absolute, or relative to the ini's folder; empty means default."""
    try:
        text = ini.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None
    m = re.search(r"(?m)^\s*userFolder\s*=\s*(.*)$", text)
    value = m.group(1).strip().strip('"') if m else ""
    if not value:
        return None
    custom = Path(value).expanduser()
    if not custom.is_absolute():
        custom = ini.parent / custom
    for cand in (custom / "current", custom):
        if cand.is_dir():
            return cand
    return None


def detect_user_folder(platform: str | None = None, home: Path | None = None, env: dict | None = None) -> Path | None:
    """The user folder: BEAMNG_USER if set, else the ini's userFolder, else the default location."""
    env = os.environ if env is None else env
    manual = env.get("BEAMNG_USER")
    if manual and Path(manual).expanduser().is_dir():
        return Path(manual).expanduser()
    if _is_windows(platform):
        local_app = env.get("LOCALAPPDATA")
        if not local_app:
            return None
        base = Path(local_app) / "BeamNG"
        defaults = [base / "BeamNG.drive" / "current", Path(local_app) / "BeamNG.drive" / "current",
                    Path(local_app) / "BeamNG.drive"]
    else:
        data = Path(env.get("XDG_DATA_HOME") or (home or Path.home()) / ".local/share")
        base = data / "BeamNG"
        defaults = [base / "BeamNG.drive" / "current"]
    custom = _user_folder_from_ini(base / "BeamNG.drive.ini")
    if custom:
        return custom
    for p in defaults:
        if p.is_dir():
            return p
    return None


def detect_game_version(game: Path) -> dict:
    """Best effort. Reports where the version string came from so it can be checked by hand."""
    for name in ("integrity.json", "version.json"):
        f = game / name
        if f.exists():
            try:
                data = load_sjson(f.read_bytes())
                if isinstance(data, dict):
                    for key in ("version", "gameVersion", "buildVersion"):
                        if isinstance(data.get(key), (str, int, float)):
                            return {"version": str(data[key]), "source": f"{name}:{key}"}
            except (OSError, ValueError):
                pass
    for name in ("version.txt", "VERSION"):
        f = game / name
        if f.exists():
            try:
                return {"version": f.read_text(encoding="utf-8", errors="ignore").strip()[:40], "source": name}
            except OSError:
                pass
    manifest = game.parent.parent / f"appmanifest_{STEAM_APP_ID}.acf"
    if manifest.exists():
        m = re.search(r'"buildid"\s+"(\d+)"', manifest.read_text(encoding="utf-8", errors="ignore"))
        if m:
            return {"version": f"steam-build-{m.group(1)}", "source": manifest.name + ":buildid"}
    return {"version": "unknown", "source": "not detected; pass --game-version"}


# --------------------------------------------------------------------------------------
# Read-only vehicle sources (zip archives or unpacked folders)
# --------------------------------------------------------------------------------------

class Source:
    """A place vehicles/<model>/... files can live. label is what shows up in provenance."""

    def __init__(self, path: Path, label: str, origin: str):
        self.path, self.label, self.origin = path, label, origin
        self._zip: zipfile.ZipFile | None = None
        self._names: list[str] | None = None

    def names(self) -> list[str]:
        if self._names is None:
            if self.path.is_dir():
                self._names = [p.relative_to(self.path).as_posix() for p in self.path.rglob("*") if p.is_file()]
            else:
                self._zip = zipfile.ZipFile(self.path, "r")
                self._names = [n for n in self._zip.namelist() if not n.endswith("/")]
        return self._names

    def read(self, name: str) -> bytes:
        if self.path.is_dir():
            return (self.path / name).read_bytes()
        assert self._zip is not None
        return self._zip.read(name)

    def open(self, name: str):
        if self.path.is_dir():
            return (self.path / name).open("rb")
        assert self._zip is not None
        return self._zip.open(name)

    def size(self, name: str) -> int:
        if self.path.is_dir():
            return (self.path / name).stat().st_size
        assert self._zip is not None
        return self._zip.getinfo(name).file_size

    def ref(self, name: str) -> str:
        return f"{self.label}!/{name}" if not self.path.is_dir() else f"{self.label}/{name}"

    def close(self) -> None:
        if self._zip is not None:
            self._zip.close()
            self._zip = None


def discover_sources(game: Path, user: Path | None, include_mods: bool) -> list[Source]:
    sources: list[Source] = []
    vdir = game / "content" / "vehicles"
    if vdir.is_dir():
        for z in sorted(vdir.glob("*.zip")):
            sources.append(Source(z, f"content/vehicles/{z.name}", "vanilla"))
    if include_mods and user:
        mods = user / "mods"
        if mods.is_dir():
            for z in sorted(mods.rglob("*.zip")):
                sources.append(Source(z, f"mods/{z.relative_to(mods).as_posix()}", "mod"))
            unpacked = mods / "unpacked"
            if unpacked.is_dir():
                for d in sorted(p for p in unpacked.iterdir() if p.is_dir()):
                    sources.append(Source(d, f"mods/unpacked/{d.name}", "mod"))
    return sources


# --------------------------------------------------------------------------------------
# JBeam helpers
# --------------------------------------------------------------------------------------

def table_rows(table):
    """Yield (row, options) for a JBeam table: skips the header row, applies modifier dicts."""
    if not isinstance(table, list):
        return
    scope: dict = {}
    header_seen = False
    for row in table:
        if isinstance(row, dict):
            scope.update(row)
        elif isinstance(row, list):
            if not header_seen:
                header_seen = True
                continue
            opts = dict(scope)
            cells = []
            for c in row:
                if isinstance(c, dict):
                    opts.update(c)
                else:
                    cells.append(c)
            yield cells, opts


def table_header(table) -> list:
    if isinstance(table, list):
        for row in table:
            if isinstance(row, list):
                return row
    return []


_SAFE_FUNCS = {"min": min, "max": max, "abs": abs, "sqrt": math.sqrt, "floor": math.floor,
               "ceil": math.ceil, "round": round, "sin": math.sin, "cos": math.cos, "pi": math.pi}


def _safe_eval(expr: str):
    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.Mod)):
            a, b = ev(node.left), ev(node.right)
            return {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b,
                    ast.Div: lambda: a / b, ast.Pow: lambda: a ** b, ast.Mod: lambda: a % b}[type(node.op)]()
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            v = ev(node.operand)
            return -v if isinstance(node.op, ast.USub) else v
        if isinstance(node, ast.Name) and node.id in _SAFE_FUNCS:
            return _SAFE_FUNCS[node.id]
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _SAFE_FUNCS:
            return _SAFE_FUNCS[node.func.id](*[ev(a) for a in node.args])
        raise ValueError("unsupported expression")

    return ev(ast.parse(expr.replace("^", "**"), mode="eval"))


def resolve_value(val, variables: dict):
    """Resolve "$var" and "$=expr" JBeam values to numbers where possible; otherwise return as-is."""
    if not isinstance(val, str) or not val.startswith("$"):
        return val
    if val.startswith("$="):
        expr = val[2:]

        def sub(m):
            v = variables.get(m.group(0))
            return repr(float(v)) if isinstance(v, (int, float)) and not isinstance(v, bool) else m.group(0)

        expr2 = re.sub(r"\$[A-Za-z_][\w]*", sub, expr)
        try:
            return _safe_eval(expr2)
        except Exception:
            return val
    return variables.get(val, val)


def as_list(x) -> list:
    if x is None:
        return []
    return list(x) if isinstance(x, (list, tuple)) else [x]


# sections whose contents are copied into the local index (needed for "real values")
ALWAYS_KEEP = {"turbocharger", "supercharger", "nitrousOxideInjection", "vehicleController",
               "soundConfig", "soundConfigExhaust", "mainTank", "mainBattery"}
SKIP_SECTION_STATS = {"information", "slotType", "slots", "slots2", "variables"}


def part_node_rows(part: dict) -> list[list]:
    """[id, x, y, z, [groups]] for every node row of a part. Positions are stored as written in the file
    (a number, or a "$variable" / "$=expression" string that `query <model> nodes` resolves for a config)."""
    rows = []
    for cells, opts in table_rows(part.get("nodes")):
        if cells and isinstance(cells[0], str):
            pos = [c if isinstance(c, (int, float, str)) and not isinstance(c, bool) else None for c in (cells[1:4] + [None] * 3)[:3]]
            rows.append([cells[0], *pos, [str(g) for g in as_list(opts.get("group")) if g]])
    return rows


def summarize_part(name: str, part: dict, ref: str, origin: str, device_names: set[str]) -> dict:
    info = part.get("information") if isinstance(part.get("information"), dict) else {}
    out: dict = {
        "name": name,
        "slotType": part.get("slotType"),
        "source": ref,
        "origin": origin,
        "title": info.get("name"),
        "authors": info.get("authors"),
        "value": info.get("value"),
        "nodes": sum(1 for _ in table_rows(part.get("nodes"))),
        "beams": sum(1 for _ in table_rows(part.get("beams"))),
        "triangles": sum(1 for _ in table_rows(part.get("triangles"))),
        "node_rows": part_node_rows(part),
        "sections": {},
        "slots": [],
    }
    for key, val in part.items():
        if key in SKIP_SECTION_STATS:
            continue
        if isinstance(val, list):
            out["sections"][key] = sum(1 for _ in table_rows(val))
        elif isinstance(val, dict):
            out["sections"][key] = len(val)
    if isinstance(part.get("slots2"), list):
        out["slot_format"] = "slots2"
        out["slot_header"] = table_header(part["slots2"])
        for cells, opts in table_rows(part["slots2"]):
            cells = cells + [None] * 5
            out["slots"].append({"id": cells[0], "allow": as_list(cells[1]), "deny": as_list(cells[2]),
                                 "default": cells[3] or "", "description": cells[4], "options": opts})
    elif isinstance(part.get("slots"), list):
        out["slot_format"] = "slots"
        out["slot_header"] = table_header(part["slots"])
        for cells, opts in table_rows(part["slots"]):
            cells = cells + [None] * 3
            out["slots"].append({"id": cells[0], "allow": [cells[0]], "deny": [], "default": cells[1] or "",
                                 "description": cells[2], "options": opts})
    if isinstance(part.get("variables"), list):
        header = table_header(part["variables"])
        idx = {h: i for i, h in enumerate(header) if isinstance(h, str)}
        vars_out = {}
        for cells, _ in table_rows(part["variables"]):
            if not cells or not isinstance(cells[0], str):
                continue
            rec = {h: (cells[i] if i < len(cells) else None) for h, i in idx.items()}
            vars_out[cells[0]] = rec
        out["variables"] = vars_out
    if isinstance(part.get("powertrain"), list):
        out["powertrain_header"] = table_header(part["powertrain"])
        out["powertrain"] = [{"type": (c + [None] * 4)[0], "name": (c + [None] * 4)[1],
                              "inputName": (c + [None] * 4)[2], "inputIndex": (c + [None] * 4)[3], "options": o}
                             for c, o in table_rows(part["powertrain"])]
    if isinstance(part.get("energyStorage"), list):
        out["energyStorage"] = [{"type": (c + [None] * 2)[0], "name": (c + [None] * 2)[1], "options": o}
                                for c, o in table_rows(part["energyStorage"])]
    if isinstance(part.get("controller"), list):
        out["controller"] = [{"fileName": c[0] if c else None, "options": o} for c, o in table_rows(part["controller"])]
    if isinstance(part.get("pressureWheels"), list):
        wopts: dict = {}
        for row in part["pressureWheels"]:
            for d in ([row] if isinstance(row, dict) else [x for x in row if isinstance(x, dict)] if isinstance(row, list) else []):
                for k in ("numRays", "radius", "hubRadius", "tireWidth", "hubWidth", "pressurePSI", "hasTire"):
                    if k in d:
                        wopts[k] = d[k]
        if wopts:
            out["wheel_options"] = wopts
        out["pressureWheels"] = [{"name": c[0] if c else None,
                                  "numRays": o.get("numRays"), "radius": o.get("radius"),
                                  "hubRadius": o.get("hubRadius"), "tireWidth": o.get("tireWidth"),
                                  "hasTire": o.get("hasTire")}
                                 for c, o in table_rows(part["pressureWheels"])]
    devices = {}
    for key, val in part.items():
        if isinstance(val, dict) and (key in device_names or key in ALWAYS_KEEP):
            devices[key] = val
    if devices:
        out["device_sections"] = devices
    return out


# --------------------------------------------------------------------------------------
# Mesh names (Collada) and level statistics
# --------------------------------------------------------------------------------------

MESH_MAX_BYTES = 512 * 1024 * 1024  # a larger .dae is recorded as skipped, not read
_DAE_TAG = re.compile(rb"<(?:geometry|node)\b[^<>]*>")
_DAE_ATTR = re.compile(r'\b(name|id)\s*=\s*"([^"]*)"')
NO_NAMES = {"node_ids": [], "node_groups": [], "material_names": [],
            "mesh_names": [], "mesh_files": [], "mesh_names_complete": True}


def dae_mesh_names(stream) -> set[str]:
    """Names of the <geometry> and <node> elements of a Collada file. Read in chunks and matched on the tags
    only, so the vertex data (nearly all of the file) is never parsed or kept in memory."""
    names: set[str] = set()
    tail = b""
    while True:
        chunk = stream.read(1 << 20)
        if not chunk:
            return names
        buf = tail + chunk
        for m in _DAE_TAG.finditer(buf):
            attrs = dict(_DAE_ATTR.findall(m.group().decode("utf-8", errors="replace")))
            name = html.unescape(attrs.get("name") or attrs.get("id") or "")
            if name:
                names.add(name)
        cut = buf.rfind(b"<")  # a tag split across two chunks is carried over
        tail = buf[cut:] if cut >= 0 and b">" not in buf[cut:] and len(buf) - cut < 65536 else b""


def collect_mesh_names(files: list) -> dict:
    """Index fields for the .dae/.cdae files of one vehicle folder. A .cdae is the game's binary cache of a
    .dae; when only the cache is shipped its mesh names are recorded as unknown."""
    have_dae = {name.lower()[:-4] for _, name in files if name.lower().endswith(".dae")}
    names: set[str] = set()
    records = []
    for src, name in sorted(files, key=lambda f: f[1].lower()):
        entry = {"file": name, "source": src.ref(name)}
        if name.lower().endswith(".cdae"):
            if name.lower()[:-5] in have_dae:
                continue
            entry["status"] = "cdae-only"
        else:
            try:
                if src.size(name) > MESH_MAX_BYTES:
                    entry["status"] = "skipped-large"
                else:
                    with src.open(name) as stream:
                        found = dae_mesh_names(stream)
                    names |= found
                    entry.update(status="parsed", names=len(found))
            except (OSError, KeyError, EOFError, zipfile.BadZipFile, zlib.error) as e:
                entry.update(status="unreadable", error=str(e)[:200])
        records.append(entry)
    return {"mesh_names": sorted(names), "mesh_files": records,
            "mesh_names_complete": all(r["status"] == "parsed" for r in records)}


def level_stats(game: Path, parse_errors: list[dict]) -> dict:
    """Counts measured from content/levels/*.zip: object classes and their fields in items.level.json, whether
    every line is one JSON object, node tuple lengths, and info.json keys. Names and counts only."""
    out: dict = {"archives": 0, "files": 0, "lines": 0, "invalid_lines": 0, "array_wrapped_files": 0,
                 "invalid_examples": [], "classes": Counter(), "fields": defaultdict(Counter),
                 "node_lengths": defaultdict(Counter), "info_keys": Counter(), "levels": {}}
    ldir = game / "content" / "levels"
    for z in sorted(ldir.glob("*.zip")) if ldir.is_dir() else []:
        src = Source(z, f"content/levels/{z.name}", "vanilla")
        try:
            names = src.names()
        except (zipfile.BadZipFile, OSError) as e:
            parse_errors.append({"file": src.label, "error": f"unreadable archive: {e}"})
            continue
        out["archives"] += 1
        for name in names:
            parts = name.split("/")
            if len(parts) < 3 or parts[0].lower() != "levels":
                continue
            base = parts[-1].lower()
            if base != "items.level.json" and not (base == "info.json" and len(parts) == 3):
                continue
            level = out["levels"].setdefault(parts[1], {"files": 0, "objects": 0, "classes": Counter()})
            try:
                data = src.read(name)
                if base == "info.json":
                    info = load_sjson(data)
                    if isinstance(info, dict):
                        out["info_keys"].update(info.keys())
                        level["info_source"] = src.ref(name)
                else:
                    _count_level_items(data, src.ref(name), out, level)
            except (JBeamError, ValueError, KeyError, OSError, RecursionError, zipfile.BadZipFile, zlib.error) as e:
                parse_errors.append({"file": src.ref(name), "error": str(e)[:200]})
        src.close()
    out["classes"], out["info_keys"] = _by_count(out["classes"]), _by_count(out["info_keys"])
    out["fields"] = {cls: _by_count(out["fields"][cls]) for cls in out["classes"]}
    out["node_lengths"] = {cls: _by_count(c) for cls, c in out["node_lengths"].items()}
    for level in out["levels"].values():
        level["classes"] = _by_count(level["classes"])
    return out


def _by_count(counter: Counter) -> dict:
    return dict(counter.most_common())


def _count_level_items(data: bytes, where: str, out: dict, level: dict) -> None:
    lines = [ln for ln in data.decode("utf-8-sig", errors="replace").splitlines() if ln.strip()]
    out["files"] += 1
    level["files"] += 1
    if lines and lines[0].lstrip().startswith("["):
        out["array_wrapped_files"] += 1
    for no, line in enumerate(lines, 1):
        out["lines"] += 1
        try:
            obj = json.loads(line)
        except ValueError:
            obj = None
        if not isinstance(obj, dict):
            out["invalid_lines"] += 1
            if len(out["invalid_examples"]) < 10:
                out["invalid_examples"].append(f"{where} (object line {no})")
            continue
        cls = str(obj.get("class") or "(no class)")
        out["classes"][cls] += 1
        level["classes"][cls] += 1
        level["objects"] += 1
        out["fields"][cls].update(obj.keys())
        if isinstance(obj.get("nodes"), list):
            out["node_lengths"][cls].update(str(len(n)) for n in obj["nodes"] if isinstance(n, list))


# --------------------------------------------------------------------------------------
# Extraction
# --------------------------------------------------------------------------------------

# --------------------------------------------------------------------------------------
# Electrics value names (names and counts only; Lua text is never stored)
# --------------------------------------------------------------------------------------

LUA_MAX_BYTES = 4 * 1024 * 1024
_LUA_COMMENT = re.compile(r"--\[\[.*?\]\]|--[^\n]*", re.S)
_LUA_ROOT = r"(?<![\w.])electrics\s*\.\s*values\b"
_LUA_OWNER_ROOT = r"(?<![\w.])M\s*\.\s*values\b"  # inside lua/vehicle/electrics.lua, the module that owns the table
_LUA_ACCESS = r"\s*(?:\.\s*([A-Za-z_]\w*)|\[\s*([\"'])([^\"'\n]+)\2\s*\]|(\[))"
_LUA_ASSIGN = re.compile(r"\s*=(?!=)")
_ELECTRICS_NAME = re.compile(r"[A-Za-z_]\w*")


def lua_electrics_names(text: str, owner: bool = False) -> tuple[set, int]:
    """Electrics value names in one Lua file: ({(name, pattern, assigned)}, number of computed keys).
    pattern is 'dotted' (electrics.values.name), 'bracket' (electrics.values["name"]), 'alias' (through a local
    such as `local ev = electrics.values`) or 'module' (M.values inside electrics.lua itself).
    A computed key such as electrics.values[name] cannot be named and is only counted."""
    text = _LUA_COMMENT.sub(" ", text)
    roots = [(_LUA_ROOT, None)]
    table = r"(?:electrics|M)" if owner else "electrics"
    aliases = set(re.findall(r"(?<![\w.])([A-Za-z_]\w*)\s*=\s*" + table + r"\s*\.\s*values\b(?![ \t]*[.\[(:])", text))
    if owner:
        roots.append((_LUA_OWNER_ROOT, "module"))
        aliases.update(re.findall(_LUA_OWNER_ROOT + r"\s*=\s*([A-Za-z_]\w*)\b(?![ \t]*[.\[(:])", text))
    roots += [(r"(?<![\w.:])" + re.escape(a) + r"\b", "alias") for a in sorted(aliases - {"electrics", "M"})]
    found: set = set()
    dynamic = 0
    for root, pattern in roots:
        for m in re.finditer(root + _LUA_ACCESS, text):
            if m.group(4):
                dynamic += 1
                continue
            name = m.group(1) or m.group(3)
            assigned = bool(_LUA_ASSIGN.match(text, m.end()))
            found.add((name, pattern or ("dotted" if m.group(1) else "bracket"), assigned))
    return found, dynamic


def _header_tables(obj):
    """Yield every JBeam table (a list whose first row is a list of column names) nested anywhere in obj."""
    if isinstance(obj, dict):
        for v in obj.values():
            yield from _header_tables(v)
    elif isinstance(obj, list):
        if obj and isinstance(obj[0], list) and all(isinstance(c, str) for c in obj[0]):
            yield obj
        for v in obj:
            yield from _header_tables(v)


def _keyed_strings(obj, key_ok):
    """Yield every string stored under a dict key that key_ok accepts, at any depth."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and key_ok(str(k)):
                yield v
            else:
                yield from _keyed_strings(v, key_ok)
    elif isinstance(obj, list):
        for v in obj:
            yield from _keyed_strings(v, key_ok)


def jbeam_electrics_declared(part: dict) -> set[str]:
    """Names a part declares for electrics: an `electricsName` column of any table (the JBeam `electrics`
    section) and any `...electricsName` option (powertrain shafts, controllers)."""
    names = set(_keyed_strings(part, lambda k: k.lower().endswith("electricsname")))
    for table in _header_tables(part):
        if "electricsName" in table[0]:
            col = table[0].index("electricsName")
            names.update(row[col] for row in table[1:] if isinstance(row, list) and len(row) > col and isinstance(row[col], str))
    return {n for n in names if _ELECTRICS_NAME.fullmatch(n)}


def jbeam_electrics_uses(part: dict) -> list[tuple[str, str]]:
    """(name, where) for the places where a part reads an electrics value by name: the `func` column of props,
    `simpleFunction` of a glowMap entry and `inputSource` of hydros. Variables and expressions are left out."""
    uses: list[tuple[str, str]] = []
    header = table_header(part.get("props"))
    col = header.index("func") if "func" in header else 0
    for cells, _opts in table_rows(part.get("props")):
        if len(cells) > col:
            uses.append((cells[col], "props func"))
    for mat, entry in (part.get("glowMap") or {}).items() if isinstance(part.get("glowMap"), dict) else []:
        fn = entry.get("simpleFunction") if isinstance(entry, dict) else None
        for name in (fn if isinstance(fn, dict) else [fn]):
            uses.append((name, f"glowMap '{mat}' simpleFunction"))
    for _cells, opts in table_rows(part.get("hydros")):
        uses.append((opts.get("inputSource"), "hydros inputSource"))
    return list(dict.fromkeys((n, w) for n, w in uses if isinstance(n, str) and _ELECTRICS_NAME.fullmatch(n)))


def new_electrics() -> dict:
    return {"set_by": Counter(), "read_by": Counter(), "jbeam": defaultdict(set), "patterns": defaultdict(set),
            "lua_files": 0, "dynamic_keys": 0}


def add_lua_electrics(acc: dict, text: str, owner: bool = False) -> None:
    found, dynamic = lua_electrics_names(text, owner)
    acc["lua_files"] += 1
    acc["dynamic_keys"] += dynamic
    for name, pattern, _assigned in found:
        acc["patterns"][pattern].add(name)
    assigned = {name for name, _p, a in found if a}
    acc["set_by"].update(assigned)
    acc["read_by"].update({name for name, _p, _a in found} - assigned)


def scan_game_lua(game: Path, acc: dict) -> None:
    """The loose vehicle Lua of the install: lua/vehicle and lua/common."""
    for sub in ("vehicle", "common"):
        root = game / "lua" / sub
        for f in sorted(root.rglob("*")) if root.is_dir() else []:
            try:
                if f.suffix.lower() != ".lua" or not f.is_file() or f.stat().st_size > LUA_MAX_BYTES:
                    continue
                owner = sub == "vehicle" and f.relative_to(root).as_posix().lower() == "electrics.lua"
                add_lua_electrics(acc, f.read_text(encoding="utf-8", errors="ignore"), owner)
            except OSError:
                continue


def finish_electrics(acc: dict) -> dict:
    jbeam = {n: len(v) for n, v in acc["jbeam"].items()}
    patterns = {k: len(v) for k, v in sorted(acc["patterns"].items())}
    patterns["jbeam"] = len(jbeam)
    return {"names": sorted(set(acc["set_by"]) | set(acc["read_by"]) | set(jbeam)),
            "set_by": dict(sorted(acc["set_by"].items())), "read_by": dict(sorted(acc["read_by"].items())),
            "jbeam": dict(sorted(jbeam.items())), "patterns": patterns,
            "lua_files": acc["lua_files"], "dynamic_keys": acc["dynamic_keys"]}


def _vehicle_of(name: str) -> str | None:
    parts = name.split("/")
    if len(parts) >= 3 and parts[0] == "vehicles":
        return parts[1]
    return None


def official_paths(game: Path) -> set[str]:
    """Lower-case virtual paths of the game's own files: loose files listed in integrity.json plus the
    contents of every archive under content/. Names only; nothing is read from inside the files."""
    paths: set[str] = set()
    integ = game / "integrity.json"
    if integ.exists():
        try:
            for row in json.loads(integ.read_text(encoding="utf-8")).get("integritydata", []):
                if isinstance(row, list) and row and isinstance(row[0], str):
                    paths.add(row[0].lstrip("/").lower())
        except (ValueError, OSError):
            pass
    content = game / "content"
    if content.is_dir():
        for z in content.rglob("*.zip"):
            try:
                with zipfile.ZipFile(z) as zf:
                    paths.update(n.replace("\\", "/").lstrip("/").lower() for n in zf.namelist() if not n.endswith("/"))
            except (zipfile.BadZipFile, OSError):
                continue
    return {p for p in paths if not p.startswith("content/")}


def extract(game: Path, user: Path | None, out_dir: Path, include_mods: bool,
            only: set[str] | None, game_version: str | None, quiet: bool = False) -> dict:
    started = time.perf_counter()
    mesh_seconds = 0.0
    game = game.resolve()
    out_dir = out_dir.resolve()
    for forbidden in filter(None, (game, user.resolve() if user else None)):
        if out_dir == forbidden or forbidden in out_dir.parents:
            raise SystemExit(f"[!] Refusing to write inside the game/user folder: {out_dir}")

    version = {"version": game_version, "source": "--game-version"} if game_version else detect_game_version(game)
    sources = discover_sources(game, user, include_mods)
    if not sources:
        raise SystemExit(f"[!] No vehicle archives found under {game / 'content' / 'vehicles'}")

    # pass 1: load every jbeam / pc / info file, grouped by vehicle folder
    raw: dict[str, dict] = defaultdict(lambda: {"jbeam": [], "pc": {}, "info": {}, "files": Counter(),
                                                 "materials": [], "meshes": [], "origins": set()})
    parse_errors: list[dict] = []
    electrics = new_electrics()
    for src in sources:
        try:
            names = src.names()
        except (zipfile.BadZipFile, OSError) as e:
            parse_errors.append({"file": src.label, "error": f"unreadable archive: {e}"})
            continue
        for name in names:
            veh = _vehicle_of(name)
            if not veh:
                continue
            low = name.lower()
            rec = raw[veh]
            rec["origins"].add(src.origin)
            ext = "".join(Path(low).suffixes[-2:]) if low.endswith(".json") else Path(low).suffix
            rec["files"][ext or "(none)"] += 1
            if only and veh not in only and veh != "common":
                continue
            try:
                if low.endswith(".jbeam"):
                    data = load_sjson(src.read(name))
                    if isinstance(data, dict):
                        rec["jbeam"].append((src, name, data))
                    else:
                        parse_errors.append({"file": src.ref(name), "error": "root is not an object"})
                elif low.endswith(".pc"):
                    data = load_sjson(src.read(name))
                    if isinstance(data, dict):
                        rec["pc"][Path(name).stem] = (src.ref(name), data)
                elif re.fullmatch(r"info(_.+)?\.json", Path(low).name) and name.count("/") == 2:
                    data = load_sjson(src.read(name))
                    if isinstance(data, dict):
                        rec["info"][Path(name).stem] = (src.ref(name), data)
                elif low.endswith("materials.json"):
                    data = load_sjson(src.read(name))
                    if isinstance(data, dict):
                        rec["materials"].append((src.ref(name), data))
                elif low.endswith((".dae", ".cdae")):
                    rec["meshes"].append((src, name))
                elif low.endswith(".lua") and "/lua/" in low and src.size(name) <= LUA_MAX_BYTES:
                    add_lua_electrics(electrics, src.read(name).decode("utf-8", errors="ignore"))
            except (JBeamError, ValueError, KeyError, OSError, RecursionError, zipfile.BadZipFile, zlib.error) as e:
                parse_errors.append({"file": src.ref(name), "error": str(e)[:200]})

    stats = new_stats()
    out_dir.mkdir(parents=True, exist_ok=True)
    veh_dir = out_dir / "vehicles"
    veh_dir.mkdir(exist_ok=True)

    def build_parts(veh: str) -> dict[str, dict]:
        rec = raw.get(veh)
        if not rec:
            return {}
        device_names = set()
        for _, _, data in rec["jbeam"]:
            for part in data.values():
                if isinstance(part, dict):
                    for cells, _ in table_rows(part.get("powertrain")):
                        if len(cells) > 1 and isinstance(cells[1], str):
                            device_names.add(cells[1])
                    for cells, _ in table_rows(part.get("energyStorage")):
                        if len(cells) > 1 and isinstance(cells[1], str):
                            device_names.add(cells[1])
        parts = {}
        nodes: set[str] = set()
        groups: set[str] = set()

        def add_group(g) -> None:
            if isinstance(g, str) and g:
                groups.add(g)
            elif isinstance(g, list):
                groups.update(str(x) for x in g if x)

        for src, name, data in rec["jbeam"]:
            for pname, part in data.items():
                if not isinstance(part, dict):
                    continue
                parts[pname] = summarize_part(pname, part, src.ref(name), src.origin, device_names)
                collect_part_stats(stats, veh, pname, part, src.origin)
                for ename in jbeam_electrics_declared(part) | {n for n, _w in jbeam_electrics_uses(part)}:
                    electrics["jbeam"][ename].add(veh)
                for cells, opts in table_rows(part.get("nodes")):
                    if cells and isinstance(cells[0], str):
                        nodes.add(cells[0])
                    add_group(opts.get("group"))
                if isinstance(part.get("pressureWheels"), list):
                    for row in part["pressureWheels"]:
                        for d in ([row] if isinstance(row, dict) else [x for x in row if isinstance(x, dict)] if isinstance(row, list) else []):
                            add_group(d.get("hubGroup")), add_group(d.get("group"))
                    for cells, _o in table_rows(part["pressureWheels"]):
                        if len(cells) >= 3:
                            add_group(cells[1]), add_group(cells[2])
        mats: set[str] = set()
        for _mref, mdata in rec["materials"]:
            for mk, m in mdata.items():
                mats.add(str(mk))
                if isinstance(m, dict) and isinstance(m.get("mapTo"), str):
                    mats.add(m["mapTo"])
        nonlocal mesh_seconds
        t0 = time.perf_counter()
        meshes = collect_mesh_names(rec["meshes"])
        mesh_seconds += time.perf_counter() - t0
        names[veh] = {"node_ids": sorted(nodes), "node_groups": sorted(groups), "material_names": sorted(mats),
                      **meshes}
        return parts

    names: dict[str, dict] = {}
    common_parts = build_parts("common")
    index = []
    for veh in sorted(raw):
        if veh == "common" or (only and veh not in only):
            continue
        rec = raw[veh]
        parts = build_parts(veh)
        if not parts and not rec["pc"]:
            continue
        info_src, info = rec["info"].get("info", (None, {}))
        configs = {}
        for cname, (cref, cdata) in sorted(rec["pc"].items()):
            cinfo_ref, cinfo = rec["info"].get(f"info_{cname}", (None, {}))
            configs[cname] = {"source": cref, "format": cdata.get("format"),
                              "parts": cdata.get("parts") if isinstance(cdata.get("parts"), dict) else {},
                              "partsTree": cdata.get("partsTree"),
                              "vars": cdata.get("vars") if isinstance(cdata.get("vars"), dict) else {},
                              "info_source": cinfo_ref, "info": cinfo}
            stats["pc_formats"][str(cdata.get("format"))] += 1
            for k in cdata:
                stats["pc_keys"][k] += 1
        for k in info:
            stats["info_keys"][k] += 1
        for ext, c in rec["files"].items():
            stats["file_types"][ext] += c
        for mref, mdata in rec["materials"]:
            collect_material_stats(stats, mdata)
        doc = {
            "model": veh,
            "origin": "mod" if rec["origins"] == {"mod"} else ("vanilla+mod" if "mod" in rec["origins"] else "vanilla"),
            "game_version": version["version"],
            "info_source": info_src,
            "info": info,
            "default_config": info.get("default_pc") if isinstance(info.get("default_pc"), str) else None,
            "main_part": next((p["name"] for p in parts.values() if "main" in as_list(p["slotType"])), None),
            "parts": parts,
            "configs": configs,
            "files": dict(rec["files"]),
            **names.get(veh, {}),
        }
        pool = dict(common_parts)
        pool.update(parts)
        resolved = resolve_config(doc, pool, doc["default_config"])
        doc["default_resolved"] = resolved
        collect_resolved_stats(stats, veh, doc, resolved, raw, pool)
        (veh_dir / f"{veh}.json").write_text(json.dumps(doc, indent=1, default=str), encoding="utf-8")
        index.append({"model": veh, "origin": doc["origin"], "name": info.get("Name"), "brand": info.get("Brand"),
                      "type": info.get("Type"), "parts": len(parts), "configs": len(configs),
                      "default_config": doc["default_config"],
                      "nodes": resolved["totals"]["nodes"], "beams": resolved["totals"]["beams"]})
        if not quiet:
            print(f"  {veh:28s} parts={len(parts):4d} configs={len(configs):3d} "
                  f"nodes={resolved['totals']['nodes']:5d} beams={resolved['totals']['beams']:6d}")

    if "common" in raw:
        for ext, c in raw["common"]["files"].items():
            stats["file_types"][ext] += c
        for _mref, mdata in raw["common"]["materials"]:
            collect_material_stats(stats, mdata)
    (veh_dir / "common.json").write_text(json.dumps({"model": "common", "game_version": version["version"],
                                                      "parts": common_parts, **names.get("common", NO_NAMES)},
                                                     indent=1, default=str), encoding="utf-8")
    for src in sources:
        src.close()
    # every node id of every indexed vehicle: lets the linter tell "defined in another vehicle" from "defined nowhere"
    all_nodes = sorted({n for v in names.values() for n in v["node_ids"]})
    (out_dir / "all_nodes.json").write_text(json.dumps(all_nodes), encoding="utf-8")
    # names of the controller modules the game ships (file names only), so a mod's controller rows can be checked
    ctrl_dir = game / "lua" / "vehicle" / "controller"
    controllers = set()
    if ctrl_dir.is_dir():
        for f in ctrl_dir.rglob("*.lua"):
            rel = f.relative_to(ctrl_dir).with_suffix("").as_posix()
            controllers.add(rel)
            if "/" in rel and rel.split("/")[-1] == rel.split("/")[-2]:
                controllers.add(rel.rsplit("/", 1)[0])  # e.g. vehicleController/vehicleController -> vehicleController
    (out_dir / "controllers.json").write_text(json.dumps(sorted(controllers)), encoding="utf-8")
    # paths of every official file (names only), so the linter can tell when a mod replaces a game file
    (out_dir / "official_paths.json.gz").write_bytes(
        gzip.compress(json.dumps(sorted(official_paths(game))).encode("utf-8")))

    # electrics value names set or read by the game's vehicle Lua and named in official JBeam (names and counts only)
    t0 = time.perf_counter()
    scan_game_lua(game, electrics)
    electrics_seconds = time.perf_counter() - t0
    electrics_doc = finish_electrics(electrics)
    (out_dir / "electrics.json").write_text(json.dumps({"game_version": version["version"], **electrics_doc}, indent=1),
                                            encoding="utf-8")

    # level statistics (counts and names only)
    t0 = time.perf_counter()
    levels = level_stats(game, parse_errors)
    level_seconds = time.perf_counter() - t0
    (out_dir / "levels.json").write_text(json.dumps({"game_version": version["version"], **levels}, indent=1),
                                         encoding="utf-8")
    mesh_files = [f for v in names.values() for f in v["mesh_files"]]

    manifest = {
        "tool": "beamgraph", "tool_version": TOOL_VERSION,
        "extracted_at": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
        "game_dir": str(game), "game_version": version["version"], "game_version_source": version["source"],
        "user_folder": str(user) if user else None, "include_mods": include_mods,
        "archives": len(sources), "vehicles": index, "parse_errors": parse_errors,
        "meshes": {"names": sum(len(v["mesh_names"]) for v in names.values()),
                   **{k: sum(1 for f in mesh_files if f["status"] == k)
                      for k in ("parsed", "cdae-only", "skipped-large", "unreadable")}},
        "levels": {k: levels[k] for k in ("archives", "files", "lines", "invalid_lines")},
        "electrics": {"names": len(electrics_doc["names"]), "set": len(electrics_doc["set_by"]),
                      "lua_files": electrics_doc["lua_files"], "patterns": electrics_doc["patterns"]},
        "timings_s": {"meshes": round(mesh_seconds, 1), "levels": round(level_seconds, 1),
                      "electrics": round(electrics_seconds, 1),
                      "total": round(time.perf_counter() - started, 1)},
        "note": "Local index of YOUR install. Do not publish or commit this folder: it derives from game content.",
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    (out_dir / "stats.json").write_text(json.dumps(finish_stats(stats), indent=1, default=str), encoding="utf-8")
    return manifest


# --------------------------------------------------------------------------------------
# Config resolution (walk the slot tree)
# --------------------------------------------------------------------------------------

def resolve_config(doc: dict, pool: dict[str, dict], config: str | None) -> dict:
    cfg = doc["configs"].get(config) if config else None
    chosen_map = dict(cfg["parts"]) if cfg else {}
    variables: dict = {}
    notes: list[str] = []
    if cfg and cfg.get("partsTree"):
        notes.append("config uses 'partsTree'; resolved through the tree")
    visited: list[dict] = []

    def walk(part_name: str, slot_id: str | None, depth: int, tree_node):
        part = pool.get(part_name)
        if part is None:
            notes.append(f"part '{part_name}' (slot '{slot_id}') not found in this vehicle or common")
            return {"slot": slot_id, "part": part_name, "missing": True, "children": []}
        visited.append(part)
        node = {"slot": slot_id, "part": part_name, "source": part["source"], "nodes": part["nodes"],
                "beams": part["beams"], "children": []}
        if depth > 40:
            notes.append(f"slot recursion limit hit at '{part_name}'")
            return node
        for slot in part.get("slots", []):
            sid = slot["id"]
            pick = None
            if isinstance(tree_node, dict) and isinstance(tree_node.get("children"), dict) and sid in tree_node["children"]:
                child_tree = tree_node["children"][sid]
                pick = child_tree.get("chosenPartName") if isinstance(child_tree, dict) else None
            else:
                child_tree = None
                if sid in chosen_map:
                    pick = chosen_map[sid]
            if pick is None:
                pick = slot.get("default") or ""
            if not pick or pick in ("none", ""):
                node["children"].append({"slot": sid, "part": None, "children": []})
                continue
            node["children"].append(walk(pick, sid, depth + 1, child_tree))
        return node

    main = doc.get("main_part")
    tree_root = cfg.get("partsTree") if cfg else None
    if isinstance(tree_root, dict) and isinstance(tree_root.get("chosenPartName"), str):
        main = tree_root["chosenPartName"]
    tree = walk(main, "main", 0, tree_root) if main else None
    if not main:
        notes.append("no part with slotType 'main' found")

    for part in visited:
        for vname, rec in (part.get("variables") or {}).items():
            variables.setdefault(vname, rec.get("default"))
    if cfg:
        variables.update(cfg.get("vars") or {})
    for _ in range(4):  # variables may reference each other
        for k, v in list(variables.items()):
            variables[k] = resolve_value(v, variables)

    devices: dict[str, dict] = {}
    for part in visited:
        for dname, dsec in (part.get("device_sections") or {}).items():
            devices.setdefault(dname, {"values": {}, "sources": []})
            devices[dname]["values"].update(dsec)
            devices[dname]["sources"].append(part["source"])

    pt_rows = []
    for part in visited:
        for row in part.get("powertrain", []):
            pt_rows.append(dict(row, part=part["name"], source=part["source"]))
    by_name = {}
    for row in pt_rows:  # a later part may redefine a device with the same name
        by_name[row["name"]] = row
    powertrain = []
    for row in by_name.values():
        params = dict(devices.get(row["name"], {}).get("values", {}))
        params.update(row.get("options") or {})
        params = {k: _resolve_deep(v, variables) for k, v in params.items()}
        entry = {"type": row["type"], "name": row["name"], "inputName": row["inputName"],
                 "inputIndex": row["inputIndex"], "defined_in": row["part"], "source": row["source"],
                 "param_sources": devices.get(row["name"], {}).get("sources", []), "params": params}
        if isinstance(params.get("torque"), list):
            entry["curve_summary"] = torque_summary(params["torque"])
        powertrain.append(entry)

    energy = []
    for part in visited:
        for row in part.get("energyStorage", []):
            params = dict(devices.get(row["name"], {}).get("values", {}))
            params.update(row.get("options") or {})
            energy.append({"type": row["type"], "name": row["name"], "defined_in": part["name"],
                           "source": part["source"], "params": {k: _resolve_deep(v, variables) for k, v in params.items()}})

    wheels = [dict(w, defined_in=p["name"]) for p in visited for w in p.get("pressureWheels", [])]
    for w in wheels:
        for k in ("numRays", "radius", "hubRadius", "tireWidth"):
            w[k] = resolve_value(w.get(k), variables)
    wheel_options = [{"part": p["name"], "source": p["source"],
                      **{k: resolve_value(v, variables) for k, v in p["wheel_options"].items()}}
                     for p in visited if p.get("wheel_options")]
    controllers = sorted({c["fileName"] for p in visited for c in p.get("controller", []) if c.get("fileName")})
    extra = {k: {"values": _resolve_deep(v["values"], variables), "sources": v["sources"]}
             for k, v in devices.items() if k in ALWAYS_KEEP}

    return {
        "config": config,
        "config_source": cfg["source"] if cfg else None,
        "tree": tree,
        "totals": {"parts": len(visited), "nodes": sum(p["nodes"] for p in visited),
                   "beams": sum(p["beams"] for p in visited), "triangles": sum(p["triangles"] for p in visited),
                   "note": "JBeam table rows only; pressureWheels add procedural nodes/beams at spawn"},
        "variables": variables,
        "powertrain": powertrain,
        "energyStorage": energy,
        "wheels": wheels,
        "wheel_options_by_part": wheel_options,
        "controllers": controllers,
        "other_sections": extra,
        "notes": notes,
    }


def _resolve_deep(v, variables):
    if isinstance(v, list):
        return [_resolve_deep(x, variables) for x in v]
    if isinstance(v, dict):
        return {k: _resolve_deep(x, variables) for k, x in v.items()}
    return resolve_value(v, variables)


def torque_summary(table: list) -> dict | None:
    pts = [(r[0], r[1]) for r in table if isinstance(r, list) and len(r) >= 2
           and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in r[:2])]
    if not pts:
        return None
    peak_t = max(pts, key=lambda p: p[1])
    peak_p = max(pts, key=lambda p: p[0] * p[1])
    kw = peak_p[0] * peak_p[1] * 2 * math.pi / 60 / 1000
    return {"points": len(pts), "peak_torque_Nm": peak_t[1], "peak_torque_rpm": peak_t[0],
            "peak_power_kW": round(kw, 1), "peak_power_hp": round(kw * 1.34102, 1), "peak_power_rpm": peak_p[0],
            "basis": "computed from the raw JBeam torque table: before friction, forced induction and "
                     "drivetrain losses, so it will not match the in-game dyno exactly"}


# --------------------------------------------------------------------------------------
# Statistics measured from the install
# --------------------------------------------------------------------------------------

def new_stats() -> dict:
    keys = ["section_names", "slot_formats", "slot_headers", "powertrain_types", "powertrain_headers",
            "controllers", "energy_types", "numRays", "pc_formats", "pc_keys", "info_keys", "file_types",
            "material_versions", "material_stage_keys", "material_top_keys", "slot_option_keys",
            "break_group_types"]
    s: dict = {k: Counter() for k in keys}
    s["examples"] = defaultdict(dict)
    s["vehicles_without_vehicleController"] = []
    s["stability"] = []
    s["odd_numRays"] = []
    s["default_fuel_over_capacity"] = []
    s["parts_total"] = 0
    s["parts_without_slotType"] = []
    return s


def _ex(stats, bucket: str, key, where: str) -> None:
    stats["examples"][bucket].setdefault(str(key), where)


def collect_part_stats(stats, veh: str, pname: str, part: dict, origin: str) -> None:
    if origin != "vanilla":
        return
    stats["parts_total"] += 1
    where = f"{veh}:{pname}"
    if not part.get("slotType"):
        stats["parts_without_slotType"].append(where)
    for key, val in part.items():
        if isinstance(val, (list, dict)) and key not in ("information",):
            stats["section_names"][key] += 1
            _ex(stats, "section_names", key, where)
    for fmt in ("slots", "slots2"):
        if isinstance(part.get(fmt), list):
            stats["slot_formats"][fmt] += 1
            stats["slot_headers"][json.dumps(table_header(part[fmt]))] += 1
            for _, opts in table_rows(part[fmt]):
                for k in opts:
                    stats["slot_option_keys"][k] += 1
    if isinstance(part.get("powertrain"), list):
        stats["powertrain_headers"][json.dumps(table_header(part["powertrain"]))] += 1
        for cells, _ in table_rows(part["powertrain"]):
            if cells:
                stats["powertrain_types"][str(cells[0])] += 1
                _ex(stats, "powertrain_types", cells[0], where)
    for cells, _ in table_rows(part.get("controller")):
        if cells:
            stats["controllers"][str(cells[0])] += 1
            _ex(stats, "controllers", cells[0], where)
    for cells, _ in table_rows(part.get("energyStorage")):
        if cells:
            stats["energy_types"][str(cells[0])] += 1
    if isinstance(part.get("pressureWheels"), list):
        # numRays usually sits in modifier rows of wheel/tire parts that have no wheel rows of their own
        for row in part["pressureWheels"]:
            dicts = [row] if isinstance(row, dict) else [x for x in row if isinstance(x, dict)] if isinstance(row, list) else []
            for d in dicts:
                if "numRays" in d:
                    nr = d["numRays"]
                    stats["numRays"][str(nr)] += 1
                    _ex(stats, "numRays", nr, where)
                    if isinstance(nr, int) and nr % 2:
                        stats["odd_numRays"].append(where)
    for _, opts in table_rows(part.get("beams")):
        if "breakGroupType" in opts:
            stats["break_group_types"][str(opts["breakGroupType"])] += 1


def collect_material_stats(stats, mdata: dict) -> None:
    for mat in mdata.values():
        if not isinstance(mat, dict):
            continue
        stats["material_versions"][str(mat.get("version"))] += 1
        for k in mat:
            stats["material_top_keys"][k] += 1
        for stage in mat.get("Stages") or []:
            if isinstance(stage, dict):
                for k in stage:
                    stats["material_stage_keys"][k] += 1


def collect_resolved_stats(stats, veh: str, doc: dict, resolved: dict, raw: dict, pool: dict) -> None:
    if doc["origin"] != "vanilla":
        return
    if resolved["tree"] and "vehicleController" not in resolved["controllers"] and "dummy" not in resolved["controllers"]:
        stats["vehicles_without_vehicleController"].append({"model": veh, "controllers": resolved["controllers"],
                                                            "type": doc["info"].get("Type"),
                                                            "has_powertrain": bool(resolved["powertrain"]),
                                                            "has_drive": any(d["type"] == "combustionEngine" or str(d["type"]).endswith("Gearbox") for d in resolved["powertrain"])})
    fuel = resolved["variables"].get("$fuel")
    for es in resolved["energyStorage"]:
        cap = es["params"].get("fuelCapacity")
        if isinstance(fuel, (int, float)) and isinstance(cap, (int, float)) and fuel > cap:
            stats["default_fuel_over_capacity"].append({"model": veh, "fuel": fuel, "capacity": cap})
    # beamSpring / nodeWeight over the default config (needs the full tables, so re-walk raw parts)
    used = set()

    def names(node):
        if node and node.get("part") and not node.get("missing"):
            used.add(node["part"])
            for c in node["children"]:
                names(c)

    names(resolved["tree"])
    variables = resolved["variables"]
    weights: dict[str, float] = {}
    beams: list[tuple] = []
    for vkey in (veh, "common"):
        for _, _, data in raw.get(vkey, {}).get("jbeam", []):
            for pname, part in data.items():
                if pname not in used or not isinstance(part, dict):
                    continue
                for cells, opts in table_rows(part.get("nodes")):
                    w = resolve_value(opts.get("nodeWeight"), variables)
                    if cells and isinstance(cells[0], str) and isinstance(w, (int, float)) and w > 0:
                        weights[cells[0]] = float(w)
                for cells, opts in table_rows(part.get("beams")):
                    sp = resolve_value(opts.get("beamSpring"), variables)
                    if len(cells) >= 2 and isinstance(sp, (int, float)) and sp > 0:
                        beams.append((cells[0], cells[1], float(sp), pname))
    ratios = []
    worst = None
    for a, b, sp, pname in beams:
        wa, wb = weights.get(a), weights.get(b)
        if wa and wb:
            r = sp / min(wa, wb)
            ratios.append(r)
            if worst is None or r > worst[0]:
                worst = (r, pname, a, b, sp, min(wa, wb))
    if ratios:
        ratios.sort()
        stats["stability"].append({
            "model": veh, "beams_measured": len(ratios),
            "median": round(ratios[len(ratios) // 2]), "p99": round(ratios[int(len(ratios) * 0.99)]),
            "max": round(ratios[-1]),
            "max_at": {"part": worst[1], "nodes": [worst[2], worst[3]], "beamSpring": worst[4], "nodeWeight": worst[5]},
            "over_1_5M": sum(1 for r in ratios if r >= 1_500_000),
        })


def finish_stats(stats: dict) -> dict:
    out = {}
    for k, v in stats.items():
        if isinstance(v, Counter):
            out[k] = dict(v.most_common())
        elif isinstance(v, defaultdict):
            out[k] = {a: dict(b) for a, b in v.items()}
        else:
            out[k] = v
    return out


# --------------------------------------------------------------------------------------
# verify-rules: BeamGraph's hard rules vs. what the install actually contains
# --------------------------------------------------------------------------------------

def verify_rules(stats: dict, manifest: dict) -> list[dict]:
    res = []

    def add(rule, where, verdict, measured):
        res.append({"rule": rule, "stated_in": where, "verdict": verdict, "measured": measured})

    nr = {k: v for k, v in stats.get("numRays", {}).items() if k != "None"}
    odd = stats.get("odd_numRays", [])
    add("pressureWheels numRays is even in every part that sets it (10-20, vanilla 16)", "AGENTS.md §2, lint_mod.py",
        "HOLDS" if nr and not odd else ("FAILS" if odd else "NO DATA"),
        {"distribution": nr, "odd_examples": odd[:5]})

    missing = stats.get("vehicles_without_vehicleController", [])
    with_pt = [m for m in missing if m.get("has_drive")]
    add("Every vehicle with a combustion engine or a gearbox declares vehicleController (props and trailers need none)", "AGENTS.md §2, lint_mod.py",
        "HOLDS" if not with_pt else "FAILS", {"with_engine_or_motor_but_no_vehicleController": with_pt[:15],
                                              "vehicles_without_any": len(missing)})

    st = stats.get("stability", [])
    over = [s for s in st if s["over_1_5M"]]
    add("beamSpring / nodeWeight < 1,500,000 (old BeamGraph rule; removed in v1.5 because official content exceeds it)",
        "removed from AGENTS.md", "HOLDS" if st and not over else ("FAILS" if over else "NO DATA"),
        {"vehicles_measured": len(st), "vehicles_exceeding": len(over),
         "highest": sorted(st, key=lambda s: -s["max"])[:5]})

    sec = stats.get("section_names", {})
    for name, where in (("slots2", "AGENTS.md §2"), ("occupantSlots", "AGENTS.md §2 (v0.40 occupants)"),
                        ("cargoStorage", "AGENTS.md §2"), ("triggers2", "AGENTS.md §2"),
                        ("pressureWheels", "AGENTS.md §2"),
                        ("soundConfig", "Engine & Exhaust Audio note"), ("turbocharger", "Forced Induction note"),
                        ("rails", "Slidenodes note"), ("torsionbars", "Hydros/Torsionbars note"),
                        ("energyStorage", "Energy Storage note"), ("glowMap", "GlowMaps note")):
        n = sec.get(name, 0)
        add(f"JBeam section '{name}' exists in official content", where,
            "HOLDS" if n else "NOT FOUND", {"parts_using_it": n, "example": stats.get("examples", {}).get("section_names", {}).get(name)})

    hdr = stats.get("slot_headers", {})
    want = json.dumps(["name", "allowTypes", "denyTypes", "default", "description"])
    s2 = {k: v for k, v in hdr.items() if "allowTypes" in k}
    add("slots2 header is [name, allowTypes, denyTypes, default, description]", "AGENTS.md §2",
        "HOLDS" if s2 and set(s2) == {want} else ("FAILS" if s2 else "NO DATA"), {"headers_seen": hdr})

    mk = stats.get("material_stage_keys", {})
    for key in ("instanceDiffuse", "metallicFactor", "clearCoatFactor", "emissiveIntensityNits", "colorPaletteMap",
                "instanceBaseColor", "baseColorMap", "normalMap", "roughnessMap", "opacityMap", "emissiveIgnoreExposure",
                "ignoreExposure"):
        add(f"Material stage key '{key}' is used by official vehicle materials", "AGENTS.md §3",
            "HOLDS" if mk.get(key) else "NOT FOUND", {"stages_using_it": mk.get(key, 0)})
    mv = stats.get("material_versions", {})
    add("Vehicle materials are PBR version 1.5", "AGENTS.md §3", "HOLDS" if mv.get("1.5") else "NOT FOUND",
        {"versions": mv})

    pf = stats.get("pc_formats", {})
    add(".pc configs use format 2", "Vehicle Configs note", "HOLDS" if pf.get("2") else "NOT FOUND",
        {"formats": pf, "top_level_keys": stats.get("pc_keys", {})})
    ft = stats.get("file_types", {})
    add("*.sktemplate.json license plate templates exist", "AGENTS.md (Skia plates)",
        "HOLDS" if any("sktemplate" in k for k in ft) else "NOT FOUND",
        {k: v for k, v in ft.items() if "sktemplate" in k or "interaction" in k})
    nst = stats.get("parts_without_slotType", [])
    add("Every JBeam part declares a non-empty slotType", "AGENTS.md (Config Sanity), lint_mod.py",
        "HOLDS" if not nst else "FAILS", {"parts_without": len(nst), "examples": nst[:8]})
    sec_occ = {k: sec.get(k, 0) for k in ("occupantSystem", "occupantSlots")}
    add("Occupants: vehicles declare 'occupantSystem'; 'occupantSlots' only appears in common occupant parts",
        "Occupant Slots note (corrected from docs)", "HOLDS" if sec_occ["occupantSystem"] else "NOT FOUND",
        {"parts_using": sec_occ, "occupantSlots_example": stats.get("examples", {}).get("section_names", {}).get("occupantSlots")})
    fo = stats.get("default_fuel_over_capacity", [])
    add("Config $fuel never exceeds fuelCapacity", "AGENTS.md (Config Sanity v0.40.5)",
        "HOLDS" if not fo else "FAILS", {"violations": fo[:10]})
    for r in res:
        r["game_version"] = manifest.get("game_version")
    return res


# --------------------------------------------------------------------------------------
# Query / presentation
# --------------------------------------------------------------------------------------

def _load_ref(ref: Path, model: str | None = None):
    mf = ref / "manifest.json"
    if not mf.exists():
        raise SystemExit(f"[!] No index at {ref}. Run:  python scripts/beamgraph.py extract")
    manifest = json.loads(mf.read_text(encoding="utf-8"))
    if model is None:
        return manifest, None
    f = ref / "vehicles" / f"{model}.json"
    if not f.exists():
        known = ", ".join(v["model"] for v in manifest["vehicles"][:60])
        raise SystemExit(f"[!] Unknown vehicle '{model}'. Indexed: {known}")
    return manifest, json.loads(f.read_text(encoding="utf-8"))


def _pool(ref: Path, doc: dict) -> dict:
    pool = {}
    cf = ref / "vehicles" / "common.json"
    if cf.exists():
        pool.update(json.loads(cf.read_text(encoding="utf-8"))["parts"])
    pool.update(doc["parts"])
    return pool


def _tree_slots(node, out=None) -> set:
    """Every slot name reachable in a resolved slot tree."""
    out = set() if out is None else out
    if node:
        out.add(node.get("slot"))
        for c in node.get("children") or []:
            _tree_slots(c, out)
    return out


def _stale_config_slots(cfg: dict | None, tree) -> list[str]:
    """Keys in a config's parts map that are not slots in the config's own resolved slot tree."""
    parts = (cfg or {}).get("parts") or {}
    slots = _tree_slots(tree)
    return sorted(k for k in parts if k not in slots)


def _fmt_tree(node, depth=0, lines=None, max_depth=99):
    lines = [] if lines is None else lines
    if node is None:
        return lines
    pad = "  " * depth
    if node.get("part") is None:
        lines.append(f"{pad}- [{node['slot']}] (empty)")
    elif node.get("missing"):
        lines.append(f"{pad}- [{node['slot']}] {node['part']}  !! not found")
    else:
        lines.append(f"{pad}- [{node['slot']}] {node['part']}  (nodes {node['nodes']}, beams {node['beams']})")
        if depth < max_depth:
            for c in node["children"]:
                _fmt_tree(c, depth + 1, lines, max_depth)
    return lines


def _fmt_powertrain(resolved: dict, verbose: bool) -> list[str]:
    rows = resolved["powertrain"]
    children = defaultdict(list)
    names = {r["name"] for r in rows}
    for r in rows:
        children[r["inputName"] if r["inputName"] in names else None].append(r)
    lines: list[str] = []

    def show(r, depth):
        p = r["params"]
        bits = []
        cs = r.get("curve_summary")
        if cs:
            bits.append(f"peak {cs['peak_torque_Nm']} Nm @ {cs['peak_torque_rpm']} rpm, "
                        f"{cs['peak_power_kW']} kW ({cs['peak_power_hp']} hp) @ {cs['peak_power_rpm']} rpm [raw curve]")
        for k in ("idleRPM", "maxRPM", "gearRatios", "gearRatio", "diffType", "diffTorqueSplit", "lsdPreload",
                  "lockTorque", "connectedWheel", "inertia", "friction", "converterDiameter", "stallRPM",
                  "torque" if not cs and not isinstance(p.get("torque"), list) else None):
            if k and k in p and not isinstance(p[k], dict):
                bits.append(f"{k}={json.dumps(p[k])}")
        lines.append(f"{'  ' * depth}- {r['name']} <{r['type']}> in#{r['inputIndex']}  " + "; ".join(bits))
        lines.append(f"{'  ' * depth}    source: {r['source']}")
        if verbose:
            for k, v in p.items():
                s = json.dumps(v)
                lines.append(f"{'  ' * depth}    {k} = {s if len(s) < 400 else s[:400] + ' …'}")
        for c in sorted(children.get(r["name"], []), key=lambda x: (x["inputIndex"] if isinstance(x["inputIndex"], int) else 0)):
            show(c, depth + 1)

    for root in children.get(None, []):
        if root["inputName"] not in (None, "dummy") and root["inputName"] not in names:
            lines.append(f"(not connected in this config: input '{root['inputName']}' is not fitted)")
        show(root, 0)
    return lines


def _query_meshes(doc: dict, args) -> int:
    if "mesh_names" not in doc:
        raise SystemExit("[!] This index has no mesh names. Re-run:  python scripts/beamgraph.py extract")
    want = (args.name or "").lower()
    names = [n for n in doc["mesh_names"] if want in n.lower()]
    if args.json:
        print(json.dumps({"game_version": doc["game_version"], "model": doc["model"], "mesh_names": names,
                          "mesh_names_complete": doc["mesh_names_complete"], "mesh_files": doc["mesh_files"]}, indent=1))
        return 0
    print(f"# {doc['model']} mesh names, game {doc['game_version']}: {len(names)} of {len(doc['mesh_names'])} "
          f"from {sum(1 for f in doc['mesh_files'] if f['status'] == 'parsed')} .dae file(s)")
    for f in doc["mesh_files"]:
        if f["status"] != "parsed":
            print(f"[{f['status']}] mesh names unknown for {f['source']}")
    if not doc["mesh_names_complete"]:
        print("The list is incomplete: a name missing here may still exist in the files above.")
    if doc["model"] != "common":
        print("Meshes shared between vehicles are listed under `query common meshes`.")
    for n in names[: args.limit]:
        print(n)
    if len(names) > args.limit:
        print(f"... {len(names) - args.limit} more (raise --limit or add a name filter)")
    return 0


def _tree_parts(node) -> set[str]:
    """Names of the parts fitted in a resolved slot tree."""
    if not isinstance(node, dict) or not node.get("part") or node.get("missing"):
        return set()
    return {node["part"]}.union(*(_tree_parts(c) for c in node.get("children") or []))


def vehicle_nodes(parts: dict, resolved: dict) -> list[dict]:
    """Every node of the given parts: id, pos (variables resolved for the config where possible), part, groups,
    and whether the part is fitted in that config."""
    fitted = _tree_parts(resolved.get("tree"))
    out = []
    for part in parts.values():
        variables = {k: v.get("default") for k, v in (part.get("variables") or {}).items()}
        variables.update(resolved.get("variables") or {})
        for nid, x, y, z, groups in part.get("node_rows") or []:
            out.append({"id": nid, "pos": [resolve_value(c, variables) for c in (x, y, z)], "part": part["name"],
                        "groups": groups, "fitted": part["name"] in fitted})
    return out


def _is_num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _query_nodes(ref: Path, doc: dict, resolved: dict, config: str | None, args) -> int:
    if any("node_rows" not in p for p in doc["parts"].values()):
        raise SystemExit("[!] This index has no node positions. Re-run:  python scripts/beamgraph.py extract")
    parts = doc["parts"]
    if args.part:
        pool = _pool(ref, doc)
        if args.part not in pool:
            close = difflib.get_close_matches(args.part, list(pool), n=6, cutoff=0.6)
            raise SystemExit(f"[!] No part '{args.part}' in '{doc['model']}' or vehicles/common."
                             + (f" Close matches: {', '.join(close)}" if close else ""))
        parts = {args.part: pool[args.part]}
    nodes = vehicle_nodes(parts, resolved)
    want = (args.name or "").lower()
    nodes = [n for n in nodes if want in n["id"].lower() and (not args.group or args.group in n["groups"])]
    skipped = 0
    if args.near:
        try:
            centre = [float(v) for v in args.near.split(",")]
            assert len(centre) == 3
        except (ValueError, AssertionError):
            raise SystemExit("[!] --near takes three numbers: --near x,y,z (metres; +X left, +Y backward, +Z up)")
        located = [n for n in nodes if all(_is_num(c) for c in n["pos"])]
        skipped = len(nodes) - len(located)
        for n in located:
            n["distance"] = round(math.dist(n["pos"], centre), 4)
        nodes = sorted((n for n in located if n["distance"] <= args.radius), key=lambda n: n["distance"])
    if args.json:
        print(json.dumps({"game_version": doc["game_version"], "model": doc["model"], "config": config,
                          "nodes": nodes, "not_located": skipped}, indent=1))
        return 0
    scope = f"part {args.part}" if args.part else f"{len(parts)} part(s) of the vehicle folder"
    print(f"# {doc['model']} nodes, game {doc['game_version']}: {len(nodes)} in {scope}"
          + (f" within {args.radius} m of {args.near}" if args.near else ""))
    print(f"Positions are as written in each part (metres; +X left, +Y backward, +Z up), variables resolved for config "
          f"'{config or '(slot defaults)'}'. A slot can move a part (nodeOffset, nodeMove), which is not applied here.")
    print("fitted = the part is in that config. A beam to a node of a part that is not fitted is lost.")
    if skipped:
        print(f"{skipped} node(s) have a position that is not a plain number and were left out of the distance search.")
    for n in nodes[: args.limit]:
        pos = " ".join(f"{c:8.3f}" if _is_num(c) else f"{str(c):>8s}" for c in n["pos"])
        dist = f" d={n['distance']:.3f}" if "distance" in n else ""
        print(f"{n['id']:16s} {pos}{dist}  {'fitted    ' if n['fitted'] else 'not fitted'}  {n['part']}"
              + (f"  groups: {', '.join(n['groups'])}" if n["groups"] else ""))
    if len(nodes) > args.limit:
        print(f"... {len(nodes) - args.limit} more (raise --limit, or narrow with --part, --group, --near or a text filter)")
    return 0


def _query_electrics(ref: Path, args) -> int:
    _load_ref(ref)
    f = ref / "electrics.json"
    if not f.exists():
        raise SystemExit("[!] This index has no electrics names. Re-run:  python scripts/beamgraph.py extract")
    el = json.loads(f.read_text(encoding="utf-8"))
    want = (args.what or "").lower()
    names = [n for n in el["names"] if want in n.lower()]
    if args.json:
        print(json.dumps({"game_version": el["game_version"], "names": names,
                          **{k: {n: el[k][n] for n in names if n in el[k]} for k in ("set_by", "read_by", "jbeam")},
                          "patterns": el["patterns"], "lua_files": el["lua_files"], "dynamic_keys": el["dynamic_keys"]}, indent=1))
        return 0
    print(f"# Electrics value names, game {el['game_version']}: {len(names)} of {len(el['names'])} "
          f"from {el['lua_files']} Lua file(s) and official JBeam")
    print("Names per pattern: " + ", ".join(f"{k} {n}" for k, n in el["patterns"].items())
          + f"; {el['dynamic_keys']} computed key(s) could not be named")
    print("A value can also be created at run time, so a name missing here is not proof that it does not exist.")
    for n in names[: args.limit]:
        where = [f"set in {el['set_by'][n]} Lua file(s)"] if n in el["set_by"] else []
        where += [f"read in {el['read_by'][n]} Lua file(s)"] if n in el["read_by"] else []
        where += [f"JBeam of {el['jbeam'][n]} vehicle folder(s)"] if n in el["jbeam"] else []
        print(f"{n:36s} {', '.join(where)}")
    if len(names) > args.limit:
        print(f"... {len(names) - args.limit} more (raise --limit or add a name filter)")
    return 0


def _query_levels(ref: Path, args) -> int:
    _load_ref(ref)
    f = ref / "levels.json"
    if not f.exists():
        raise SystemExit("[!] This index has no level statistics. Re-run:  python scripts/beamgraph.py extract")
    lv = json.loads(f.read_text(encoding="utf-8"))
    cls = args.cls
    if cls and cls not in lv["classes"]:
        close = difflib.get_close_matches(cls.lower(), [c.lower() for c in lv["classes"]], n=6, cutoff=0.5)
        close = [c for c in lv["classes"] if c.lower() in close]
        raise SystemExit(f"[!] No object of class '{cls}' in the indexed levels (game {lv['game_version']})."
                         + (f" Close matches: {', '.join(close)}" if close else ""))
    if cls:
        per_level = {name: v["classes"][cls] for name, v in lv["levels"].items() if cls in v["classes"]}
        payload = {"game_version": lv["game_version"], "class": cls, "objects": lv["classes"][cls],
                   "fields": lv["fields"][cls], "node_lengths": lv["node_lengths"].get(cls, {}), "levels": per_level}
    else:
        payload = lv
    if args.json:
        print(json.dumps(payload, indent=1))
        return 0
    if cls:
        print(f"# {cls}: {payload['objects']} object(s) in {len(per_level)} level(s), game {lv['game_version']}")
        print("## Fields (objects that set them)")
        for k, n in list(payload["fields"].items())[: args.limit]:
            print(f"  {k}: {n}")
        if payload["node_lengths"]:
            print("## Values per `nodes` entry: " + ", ".join(f"{k} values in {n} node(s)" for k, n in payload["node_lengths"].items()))
        print("## Levels")
        for name, n in sorted(per_level.items(), key=lambda kv: -kv[1]):
            print(f"  {name}: {n}")
        return 0
    print(f"# Level statistics, game {lv['game_version']}: {lv['archives']} archive(s), {lv['files']} "
          f"items.level.json file(s), {lv['lines']} object line(s)")
    if lv["invalid_lines"] or lv["array_wrapped_files"]:
        print(f"Line-delimited check: {lv['invalid_lines']} line(s) are not one JSON object; "
              f"{lv['array_wrapped_files']} file(s) start with '['")
        for ex in lv["invalid_examples"]:
            print(f"  e.g. {ex}")
    else:
        print("Line-delimited check: every line is one JSON object; no file is wrapped in an array")
    print(f"\n## Object classes (top {min(args.limit, len(lv['classes']))} of {len(lv['classes'])}; "
          "fields: query find --class <Class>)")
    for k, n in list(lv["classes"].items())[: args.limit]:
        print(f"  {k}: {n}")
    print("\n## Levels")
    for name, v in sorted(lv["levels"].items()):
        print(f"  {name:28s} files={v['files']:4d} objects={v['objects']:6d}")
    print("\n## info.json keys (levels that set them)")
    for k, n in lv["info_keys"].items():
        print(f"  {k}: {n}")
    return 0


QUERY_WHAT = ("summary", "parts", "slots", "powertrain", "part", "config", "configs", "energy", "variables", "meshes", "nodes")


def cmd_query(args) -> int:
    ref = Path(args.ref)
    if args.model == "list":
        manifest, _ = _load_ref(ref)
        if getattr(args, "json", False):
            print(json.dumps({"game_version": manifest["game_version"], "vehicles": manifest["vehicles"]}, indent=1))
            return 0
        print(f"# Indexed vehicles — game {manifest['game_version']} ({manifest['game_version_source']})")
        for v in manifest["vehicles"]:
            print(f"{v['model']:28s} {str(v['brand'] or ''):14s} {str(v['name'] or ''):28s} parts={v['parts']:4d} "
                  f"configs={v['configs']:3d} default={v['default_config']} [{v['origin']}]")
        return 0
    if args.model == "electrics":
        return _query_electrics(ref, args)
    if args.what and args.what not in QUERY_WHAT:
        raise SystemExit(f"[!] Unknown query '{args.what}'. Choose from: {', '.join(QUERY_WHAT)}")
    if args.model == "levels" or (args.model == "find" and args.cls):
        return _query_levels(ref, args)
    if args.model == "find":
        manifest, _ = _load_ref(ref)
        hits = []
        for f in sorted((ref / "vehicles").glob("*.json")):
            doc = json.loads(f.read_text(encoding="utf-8"))
            for p in doc["parts"].values():
                if args.slot_type and args.slot_type in as_list(p["slotType"]):
                    hits.append((doc["model"], p["name"], f"slotType match", p["source"]))
                if args.section and args.section in p["sections"]:
                    hits.append((doc["model"], p["name"], f"{args.section} rows={p['sections'][args.section]}", p["source"]))
                if args.part and args.part.lower() in p["name"].lower():
                    hits.append((doc["model"], p["name"], f"slotType={p['slotType']}", p["source"]))
                if args.slot_type:
                    for s in p["slots"]:
                        if args.slot_type == s["id"] or args.slot_type in s["allow"]:
                            hits.append((doc["model"], p["name"], f"offers slot '{s['id']}' default='{s['default']}'", p["source"]))
        if args.json:
            print(json.dumps([dict(zip(("model", "part", "match", "source"), h)) for h in hits], indent=1))
        else:
            print(f"# {len(hits)} match(es) — game {manifest['game_version']}")
            for h in hits[: args.limit]:
                print(f"{h[0]:20s} {h[1]:40s} {h[2]}\n    source: {h[3]}")
            if len(hits) > args.limit:
                print(f"... {len(hits) - args.limit} more (raise --limit)")
        return 0

    manifest, doc = _load_ref(ref, args.model)
    what = args.what or "summary"
    if what == "meshes":
        return _query_meshes(doc, args)
    config = args.config or doc.get("default_config")
    if config and config not in doc["configs"]:
        raise SystemExit(f"[!] Unknown config '{config}'. Available: {', '.join(sorted(doc['configs']))}")
    resolved = doc["default_resolved"] if config == doc.get("default_config") else resolve_config(doc, _pool(ref, doc), config)
    head = f"# {doc['model']} — config: {config or '(slot defaults)'} — game {doc['game_version']} [{doc['origin']}]"
    if what == "nodes":
        return _query_nodes(ref, doc, resolved, config, args)

    if what == "part":
        if not args.name:
            raise SystemExit("[!] usage: query <model> part <partName>")
        p = _pool(ref, doc).get(args.name)
        if not p:
            raise SystemExit(f"[!] No part '{args.name}'")
        print(json.dumps(p, indent=1) if args.json else json.dumps(p, indent=1))
        return 0
    if args.json:
        payload = {"summary": {"model": doc["model"], "info": doc["info"], "info_source": doc["info_source"],
                               "config": config, "totals": resolved["totals"], "controllers": resolved["controllers"],
                               "wheels": resolved["wheels"], "notes": resolved["notes"],
                               "configs": sorted(doc["configs"])},
                   "parts": [{k: p[k] for k in ("name", "slotType", "source", "nodes", "beams")} for p in doc["parts"].values()],
                   "slots": resolved["tree"], "powertrain": resolved["powertrain"],
                   "config": doc["configs"].get(config), "energy": resolved["energyStorage"],
                   "variables": resolved["variables"]}.get(what)
        print(json.dumps({"game_version": doc["game_version"], what: payload}, indent=1, default=str))
        return 0

    print(head)
    if what == "summary":
        info = doc["info"]
        print(f"Name: {info.get('Brand', '')} {info.get('Name', '')}  | Type: {info.get('Type')}  | "
              f"Years: {info.get('Years')}  | Country: {info.get('Country')}")
        print(f"info source: {doc['info_source']}")
        t = resolved["totals"]
        print(f"Parts in vehicle folder: {len(doc['parts'])} | configs: {len(doc['configs'])} | main part: {doc['main_part']}")
        print(f"Resolved config: {t['parts']} parts, {t['nodes']} nodes, {t['beams']} beams, {t['triangles']} triangles "
              f"({t['note']})")
        print(f"Controllers: {', '.join(resolved['controllers']) or '-'}")
        print(f"Wheels: {', '.join(str(w['name']) for w in resolved['wheels']) or '-'}")
        for wo in resolved.get("wheel_options_by_part", []):
            vals = ", ".join(f"{k}={wo[k]}" for k in ("numRays", "radius", "tireWidth", "hubRadius", "pressurePSI") if k in wo)
            print(f"  wheel settings in part {wo['part']}: {vals}")
        cinfo = (doc["configs"].get(config) or {}).get("info") or {}
        if cinfo:
            keep = {k: cinfo[k] for k in ("Configuration", "Power", "Torque", "Weight", "Top Speed", "0-100 km/h",
                                          "Drivetrain", "Transmission", "Fuel Type", "Value") if k in cinfo}
            print(f"Game-measured stats ({doc['configs'][config]['info_source']}): {json.dumps(keep)}")
        print("\n## Powertrain")
        print("\n".join(_fmt_powertrain(resolved, False)) or "(none)")
        if resolved["energyStorage"]:
            print("\n## Energy storage")
            for e in resolved["energyStorage"]:
                print(f"- {e['name']} <{e['type']}> {json.dumps({k: v for k, v in e['params'].items() if not isinstance(v, (dict, list))})}")
        print("\n## Slot tree (top 2 levels; use `slots` for all)")
        print("\n".join(_fmt_tree(resolved["tree"], max_depth=1)))
        for nline in resolved["notes"]:
            print(f"note: {nline}")
    elif what == "parts":
        for p in sorted(doc["parts"].values(), key=lambda p: p["name"]):
            print(f"{p['name']:44s} slotType={json.dumps(p['slotType'])} nodes={p['nodes']} beams={p['beams']} "
                  f"slots={len(p['slots'])}\n    source: {p['source']}")
    elif what == "slots":
        print("\n".join(_fmt_tree(resolved["tree"])))
    elif what == "powertrain":
        print("\n".join(_fmt_powertrain(resolved, args.verbose)) or "(none)")
        for k, v in resolved["other_sections"].items():
            print(f"\n## {k}  (sources: {', '.join(v['sources'])})")
            s = json.dumps(v["values"], indent=1)
            print(s if args.verbose or len(s) < 1500 else s[:1500] + "\n … (use --verbose)")
    elif what == "config":
        cfg = doc["configs"].get(config)
        print(json.dumps(cfg, indent=1))
        stale = _stale_config_slots(cfg, resolved["tree"])
        if stale:
            print(f"\n[note] {len(stale)} key(s) in this config's parts name no slot in the current slot tree, so the "
                  f"game ignores them: {', '.join(stale)}. Leave them out when you copy the config.", file=sys.stderr)
    elif what == "energy":
        print(json.dumps(resolved["energyStorage"], indent=1))
    elif what == "variables":
        print(json.dumps(resolved["variables"], indent=1))
    elif what == "configs":
        for cname, c in sorted(doc["configs"].items()):
            i = c.get("info") or {}
            print(f"{cname:36s} {str(i.get('Configuration') or ''):36s} power={i.get('Power')} torque={i.get('Torque')} weight={i.get('Weight')}")
    return 0


# --------------------------------------------------------------------------------------
# Other commands
# --------------------------------------------------------------------------------------

def _resolve_game(args) -> tuple[Path, Path | None]:
    game = Path(args.game).expanduser() if args.game else detect_install()
    if not game or not is_game_dir(game):
        raise SystemExit("[!] Could not find BeamNG.drive. Pass --game \"<path to BeamNG.drive>\" "
                         "(the folder that contains content/vehicles).")
    user = Path(args.user).expanduser() if getattr(args, "user", None) else detect_user_folder()
    return game, user


def cmd_extract(args) -> int:
    game, user = _resolve_game(args)
    only = {v.strip() for v in args.vehicles.split(",")} if args.vehicles else None
    print(f"[i] Game: {game}\n[i] User folder: {user}\n[i] Output: {args.ref}  (read-only on the game side)")
    manifest = extract(game, user, Path(args.ref), args.include_mods, only, args.game_version, quiet=args.quiet)
    print(f"[OK] {len(manifest['vehicles'])} vehicles indexed from {manifest['archives']} archives — "
          f"game version {manifest['game_version']} ({manifest['game_version_source']}); "
          f"{len(manifest['parse_errors'])} file(s) could not be parsed (see manifest.json).")
    m, lv, t = manifest["meshes"], manifest["levels"], manifest["timings_s"]
    unknown = m["cdae-only"] + m["skipped-large"] + m["unreadable"]
    print(f"[i] Mesh names: {m['names']} from {m['parsed']} .dae file(s) in {t['meshes']} s"
          + (f"; names unknown for {unknown} file(s) ({m['cdae-only']} .cdae without a .dae, "
             f"{m['skipped-large']} too large, {m['unreadable']} unreadable)" if unknown else ""))
    print(f"[i] Levels: {lv['lines']} object line(s) in {lv['files']} items.level.json file(s) from "
          f"{lv['archives']} archive(s) in {t['levels']} s; {lv['invalid_lines']} line(s) are not one JSON object")
    el = manifest["electrics"]
    print(f"[i] Electrics names: {el['names']} ({el['set']} assigned in Lua) from {el['lua_files']} Lua file(s) "
          f"and official JBeam in {t['electrics']} s")
    print(f"[i] Total time: {t['total']} s")
    return 0


def cmd_stats(args) -> int:
    ref = Path(args.ref)
    manifest, _ = _load_ref(ref)
    stats = json.loads((ref / "stats.json").read_text(encoding="utf-8"))
    if args.json:
        print(json.dumps(stats, indent=1))
        return 0
    print(f"# Vanilla statistics — game {manifest['game_version']} — {stats.get('parts_total')} parts, "
          f"{len(manifest['vehicles'])} vehicles")
    for key in ("slot_formats", "numRays", "powertrain_types", "controllers", "energy_types", "pc_formats",
                "material_versions", "break_group_types"):
        top = list(stats.get(key, {}).items())[: args.top]
        print(f"\n## {key}\n" + "\n".join(f"  {k}: {v}" for k, v in top))
    print(f"\n## section_names (top {args.top} of {len(stats.get('section_names', {}))})")
    for k, v in list(stats.get("section_names", {}).items())[: args.top]:
        print(f"  {k}: {v}")
    return 0


def cmd_verify(args) -> int:
    ref = Path(args.ref)
    manifest, _ = _load_ref(ref)
    stats = json.loads((ref / "stats.json").read_text(encoding="utf-8"))
    res = verify_rules(stats, manifest)
    (ref / "rule-check.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    if args.json:
        print(json.dumps(res, indent=1, default=str))
        return 0
    print(f"# BeamGraph rules vs. your install — game {manifest['game_version']}")
    for r in res:
        print(f"[{r['verdict']:9s}] {r['rule']}   ({r['stated_in']})")
        if r["verdict"] != "HOLDS" or args.verbose:
            s = json.dumps(r["measured"], default=str)
            print(f"            measured: {s if len(s) < 600 else s[:600] + ' …'}")
    bad = sum(1 for r in res if r["verdict"] != "HOLDS")
    print(f"\n{len(res) - bad}/{len(res)} rules hold on this install. Full details: {ref / 'rule-check.json'}")
    return 0


def cmd_doctor(args) -> int:
    """Report what the tool can see, without changing anything."""
    ok = True

    def line(state: str, text: str) -> None:
        print(f"[{state:4s}] {text}")

    line("ok", f"Python {sys.version.split()[0]} on {sys.platform}")
    game = Path(args.game).expanduser() if args.game else detect_install()
    ref = Path(args.ref)
    mf = ref / "manifest.json"
    index_ok = mf.exists() and any((ref / "vehicles").glob("*.json"))
    if game and is_game_dir(game):
        ver = detect_game_version(game)
        zips = len(list((game / "content" / "vehicles").glob("*.zip")))
        line("ok", f"Game folder: {game}")
        line("ok" if zips else "FAIL", f"Vehicle archives found: {zips}")
        line("ok" if ver["version"] != "unknown" else "warn", f"Game version: {ver['version']} (from {ver['source']})")
        ok = ok and bool(zips)
    elif index_ok:
        line("warn", "Game folder not found, but the index is present: query, scaffold and lint_mod.py work from the index. "
                     "Pass --game \"<path to BeamNG.drive>\" to compare versions or to re-run extract")
        ver = None
    else:
        line("FAIL", "BeamNG.drive not found and there is no index. Pass --game \"<path to BeamNG.drive>\" "
                     "(folder containing content/vehicles), then run extract")
        ok, ver = False, None
    user = detect_user_folder()
    line("ok" if user else "warn", f"User folder: {user or 'not found (only needed for --include-mods)'}")
    if mf.exists():
        m = json.loads(mf.read_text(encoding="utf-8"))
        line("ok", f"Index: {ref} ({len(m.get('vehicles', []))} vehicles, built {m.get('extracted_at')}, game {m.get('game_version')})")
        if m.get("parse_errors"):
            line("warn", f"{len(m['parse_errors'])} file(s) could not be parsed at extract time (see manifest.json)")
        if ver and ver["version"] != "unknown" and m.get("game_version") != ver["version"]:
            line("warn", f"Index was built from game {m.get('game_version')} but the install is {ver['version']}: re-run extract")
    else:
        line("warn", f"No index at {ref}: run `python scripts/beamgraph.py extract`")
    if game and (ref.resolve() == game.resolve() or game.resolve() in ref.resolve().parents):
        line("FAIL", "Index folder is inside the game folder; choose another --ref")
        ok = False
    return 0 if ok else 1


def vehicle_slot_types(doc: dict, common_parts: dict) -> dict[str, list[dict]]:
    """Slot types a part can be fitted into on this vehicle: those accepted by slots of the vehicle's own parts,
    plus those of vehicles/common parts that can themselves be fitted. Maps type -> the slots accepting it."""
    offers: dict[str, list[dict]] = defaultdict(list)

    def add(part: dict) -> None:
        for slot in part.get("slots") or []:
            for t in slot.get("allow") or []:
                offers[str(t)].append({"part": part["name"], "slot": slot["id"], "default": slot.get("default") or "",
                                       "source": part["source"]})

    for part in doc["parts"].values():
        add(part)
    pending = dict(common_parts)
    while True:
        fitted = [n for n, p in pending.items() if any(t in offers for t in as_list(p.get("slotType")))]
        if not fitted:
            return dict(offers)
        for n in fitted:
            add(pending.pop(n))


def scaffold_text(part_name: str, slot_type: str, author: str, model: str) -> str:
    q = json.dumps
    return (f"""{{
{q(part_name)}: {{
    "information": {{
        "authors": {q(author)},
        "name": {q(part_name.replace("_", " "))}
    }},
    "slotType": {q(slot_type)},
    // A part without a mesh (a weight, a brace) is fine: delete the "flexbodies" table.
    "flexbodies": [
        ["mesh", "[group]:", "nonFlexMaterials"]
    ],
    "nodes": [
        ["id", "posX", "posY", "posZ"]
    ],
    "beams": [
        ["id1:", "id2:"]
        // Attach to the vehicle by naming its node ids, e.g. ["{author}1", "<id of a {model} node>"].
        // Find ids and positions:  python scripts/beamgraph.py query {model} nodes --near x,y,z --radius 0.3
    ]
}}
}}
""")


def cmd_scaffold(args) -> int:
    ref = Path(args.ref)
    manifest, doc = _load_ref(ref, args.model)
    if not re.fullmatch(r"[A-Za-z0-9_]+", args.name):
        raise SystemExit("[!] --name may only contain letters, digits and '_' (it becomes a folder and part name)")
    pool = _pool(ref, doc)
    offers = vehicle_slot_types(doc, {n: p for n, p in pool.items() if n not in doc["parts"]})
    slot = args.slot_type
    if slot not in offers:
        msg = f"[!] No slot of '{args.model}' accepts slot type '{slot}' (game {doc['game_version']})."
        named = sorted({t for t, rows in offers.items() if any(r["slot"] == slot for r in rows)})
        if named:
            msg += f" '{slot}' is the name of a slot; the types it accepts are: {', '.join(named)}"
        close = difflib.get_close_matches(slot, list(offers), n=8, cutoff=0.6)
        close += [t for t in sorted(offers) if slot.lower() in t.lower() and t not in close][:8]
        if close:
            msg += f" Close matches: {', '.join(close)}"
        raise SystemExit(msg + f"\n    Slots of this vehicle: python scripts/beamgraph.py query {args.model} slots")
    part_name = f"{args.name}_{re.sub(r'[^A-Za-z0-9_]+', '_', slot)}"
    if part_name in pool:
        raise SystemExit(f"[!] The game already has a part named '{part_name}'. Choose another --name.")

    out = Path(args.out).expanduser().resolve()
    target = out / "vehicles" / args.model / args.name / f"{part_name}.jbeam"
    forbidden = [manifest.get("game_dir"), manifest.get("user_folder"), detect_install(), detect_user_folder()]
    for f in {Path(f).resolve() for f in forbidden if f}:
        if target == f or f in target.parents:
            raise SystemExit(f"[!] Refusing to write inside the game/user folder: {target}")
    if target.exists():
        raise SystemExit(f"[!] {target} already exists; nothing was written.")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("x", encoding="utf-8", newline="\n") as fh:
        fh.write(scaffold_text(part_name, slot, args.name, args.model))

    print(f"[OK] Wrote {target}")
    print(f"Part '{part_name}' has slotType '{slot}' (taken from the index, game {doc['game_version']}). "
          "Slots that accept it:")
    for row in offers[slot][:6]:
        print(f"  part {row['part']}, slot '{row['slot']}', default part '{row['default'] or '(empty)'}'\n"
              f"    source: {row['source']}")
    default = next((r["default"] for r in offers[slot] if r["default"]), None)
    print("Next:")
    if default:
        print(f"  1. See what the stock part in that slot defines:  python scripts/beamgraph.py query {args.model} part {default}")
    else:
        print(f"  1. See the parts that fit that slot:  python scripts/beamgraph.py query find --slot-type {slot}")
    print(f"  2. Find the nodes to attach to:  python scripts/beamgraph.py query {args.model} nodes --near x,y,z --radius 0.3\n"
          "     (also --part <partName>, --group <group>). Use nodes of parts marked 'fitted'.")
    print("  3. Fill in the `nodes` and `beams` rows. For a visible part also fill in `flexbodies` and put your own\n"
          f"     .dae and materials next to the .jbeam, with names that start with '{args.name}' so they cannot collide\n"
          "     with game files. A part without a mesh is fine: delete the `flexbodies` table.")
    print(f"  4. Check it:  python scripts/lint_mod.py \"{out}\"")
    print("  5. Load it in game: choose the part in that slot of the parts menu, or let the harness do it:\n"
          f"     python scripts/ingame_test.py --mod \"{out}\" --model {args.model} --config <.pc with the part> "
          f"--expect-part {part_name}")
    return 0


def cmd_lint_vanilla(args) -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import lint_mod  # noqa: E402

    game, _ = _resolve_game(args)
    ref = Path(args.ref)
    ref.mkdir(parents=True, exist_ok=True)
    only = {v.strip() for v in args.vehicles.split(",")} if args.vehicles else None
    by_rule: Counter = Counter()
    examples: dict[str, str] = {}
    elsewhere: Counter = Counter()
    totals = {"vehicles": 0, "error_free": 0, "errors": 0, "warnings": 0, "meshes_unverified": 0}
    report = []

    def _finding_kind(level: str, msg: str) -> str:
        """A finding with its names and numbers replaced by '#', so the same rule counts as one kind."""
        key = re.sub(r"^\[[^\]]*\]\s*", "", msg)
        key = re.sub(r"'[^']*'|\"[^\"]*\"|\S+\.(jbeam|json|pc|dae|png|lua)\S*|\S+:\S+|[\d,]+(\.\d+)?", "#", key)
        return level[:-1].upper() + ": " + re.sub(r"(# ?)+", "# ", key)[:100]

    for z in sorted((game / "content" / "vehicles").glob("*.zip")):
        if z.stem == "common" or (only and z.stem not in only):
            continue
        try:
            # lint_mod unpacks the light files into a temp dir; the archive is only read. Only vehicles/common is
            # taken from the index, so each official vehicle must resolve against itself plus common.
            r = lint_mod.lint_mod(z, ref=ref if (ref / "manifest.json").exists() else None, base_from_index=False)
        except Exception as e:  # a crash on official content is itself a finding
            r = {"errors": [f"LINTER CRASH: {type(e).__name__}: {e}"], "warnings": []}
        # A "N more finding(s) not listed" line is not a finding: its N findings are counted under their own kind.
        n = {"errors": 0, "warnings": 0}
        for level in ("errors", "warnings"):
            for msg in r.get(level, []):
                if msg.endswith(lint_mod.SUMMARY_TAIL):
                    continue
                key = _finding_kind(level, msg)
                by_rule[key] += 1
                n[level] += 1
                examples.setdefault(key, f"{z.stem}: {msg[:200]}")
        for s in r.get("suppressed", []):
            level = s["level"] + "s"
            by_rule[_finding_kind(level, s["sample"])] += s["count"]
            n[level] += s["count"]
        metrics = r.get("metrics", {})
        elsewhere.update(metrics.get("resolved_elsewhere", {}))
        totals["vehicles"] += 1
        totals["error_free"] += not n["errors"]
        totals["errors"] += n["errors"]
        totals["warnings"] += n["warnings"]
        totals["meshes_unverified"] += metrics.get("meshes_unverified", 0)
        report.append({"vehicle": z.stem, "errors": r.get("errors", []), "warnings": r.get("warnings", []),
                       "error_count": n["errors"], "warning_count": n["warnings"]})
        print(f"  {z.stem:28s} errors={n['errors']:4d} warnings={n['warnings']:4d}")
    (ref / "lint-vanilla.json").write_text(json.dumps({"totals": totals, "resolved_elsewhere": dict(elsewhere),
                                                        "by_rule": dict(by_rule.most_common()), "examples": examples,
                                                        "vehicles": report}, indent=1), encoding="utf-8")
    print(f"\n{totals['errors']} errors and {totals['warnings']} warnings in {totals['vehicles']} official archives "
          f"({totals['error_free']} error-free), {len(by_rule)} kinds. Findings left out of the lists are counted.")
    if elsewhere:
        print("Not reported, because another official vehicle defines the name: "
              + ", ".join(f"{k} {v}" for k, v in sorted(elsewhere.items())))
    if totals["meshes_unverified"]:
        print(f"Not reported: {totals['meshes_unverified']} mesh name(s) that could not be checked, because the archive "
              f"or vehicles/common ships cached meshes (.cdae without a .dae).")
    print("\n# Findings on OFFICIAL content (each is a true finding about an official file, a linter false positive "
          "or a wrong vault rule)")
    for key, count in by_rule.most_common(40):
        print(f"{count:6d}  {key}\n        e.g. {examples.get(key, '(not listed)')}")
    return 0


_QUERY_FLAGS = {"--json", "--verbose", "-h", "--help"}


def _positionals_first(argv: list[str]) -> list[str]:
    """Put the positional arguments of `query` before its options. Python 3.10's argparse rejects an optional
    positional that comes after an option (`query covet nodes --part x n1`); newer versions accept it."""
    if "query" not in argv:
        return argv
    at = argv.index("query")
    positionals, options, rest = [], [], argv[at + 1:]
    i = 0
    while i < len(rest):
        tok = rest[i]
        if tok.startswith("-") and not _is_number(tok):
            options.append(tok)
            if tok not in _QUERY_FLAGS and "=" not in tok and i + 1 < len(rest):
                options.append(rest[i + 1])
                i += 1
        else:
            positionals.append(tok)
        i += 1
    return argv[:at + 1] + positionals + options


def _is_number(tok: str) -> bool:
    try:
        float(tok)
        return True
    except ValueError:
        return False


def cmd_snapshot(args) -> int:
    import game_diff
    ref = Path(args.ref)
    if not (ref / "manifest.json").exists():
        print(f"No index in {ref}. Run 'extract' first.")
        return 1
    out = game_diff.write_snapshot(ref)
    print(f"[OK] snapshot -> {out}")
    return 0


def cmd_diff(args) -> int:
    import game_diff
    d = game_diff.diff(game_diff.load(args.old), game_diff.load(args.new))
    print(json.dumps(d, indent=1) if args.json else game_diff.render(d))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="beamgraph", description=__doc__.split("\n\n")[0])
    ap.add_argument("--ref", default=str(DEFAULT_REF), help="index folder (default: <vault>/_ref)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    e = sub.add_parser("extract", help="index vehicles from your install (read-only)")
    e.add_argument("--game"), e.add_argument("--user"), e.add_argument("--game-version")
    e.add_argument("--include-mods", action="store_true", help="also index <user folder>/mods")
    e.add_argument("--vehicles", help="comma-separated folder names to limit to")
    e.add_argument("--quiet", action="store_true")
    e.set_defaults(fn=cmd_extract)

    q = sub.add_parser("query", help="query the index")
    q.add_argument("model", help="vehicle folder name, or 'list', 'find', 'levels' or 'electrics'")
    q.add_argument("what", nargs="?", help=f"one of: {', '.join(QUERY_WHAT)}; with 'electrics': optional name filter")
    q.add_argument("name", nargs="?", help="part name for 'part'; optional name filter for 'meshes' and 'nodes'")
    q.add_argument("--near", help="with 'nodes': x,y,z in metres; lists nodes within --radius, nearest first")
    q.add_argument("--radius", type=float, default=0.3, help="with --near: distance in metres (default 0.3)")
    q.add_argument("--group", help="with 'nodes': only nodes of this node group")
    q.add_argument("--config"), q.add_argument("--slot-type"), q.add_argument("--section"), q.add_argument("--part")
    q.add_argument("--class", dest="cls", help="with 'find': level object class, e.g. TSStatic")
    q.add_argument("--limit", type=int, default=40)
    q.add_argument("--json", action="store_true"), q.add_argument("--verbose", action="store_true")
    q.set_defaults(fn=cmd_query)

    s = sub.add_parser("stats", help="cross-vehicle statistics from the index")
    s.add_argument("--top", type=int, default=25), s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_stats)

    v = sub.add_parser("verify-rules", help="test BeamGraph's rules against the index")
    v.add_argument("--json", action="store_true"), v.add_argument("--verbose", action="store_true")
    v.set_defaults(fn=cmd_verify)

    d = sub.add_parser("doctor", help="check install detection and index freshness (changes nothing)")
    d.add_argument("--game")
    d.set_defaults(fn=cmd_doctor)

    sc = sub.add_parser("scaffold", help="write a minimal add-on part for a vehicle slot (never into the game folder)")
    sc.add_argument("model"), sc.add_argument("slot_type")
    sc.add_argument("--name", required=True, help="your mod prefix: folder name and start of the part name")
    sc.add_argument("--out", default=".", help="mod folder to write into (default: current folder)")
    sc.set_defaults(fn=cmd_scaffold)

    lv = sub.add_parser("lint-vanilla", help="run lint_mod.py over official vehicles")
    lv.add_argument("--game"), lv.add_argument("--vehicles")
    lv.set_defaults(fn=cmd_lint_vanilla)

    sn = sub.add_parser("snapshot", help="save a small summary of the index in <ref>/snapshots/ for later diffs")
    sn.set_defaults(fn=cmd_snapshot)

    df = sub.add_parser("diff", help="what changed between two game versions (snapshot files or index folders)")
    df.add_argument("old"), df.add_argument("new"), df.add_argument("--json", action="store_true")
    df.set_defaults(fn=cmd_diff)

    args = ap.parse_args(_positionals_first(sys.argv[1:] if argv is None else list(argv)))
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
