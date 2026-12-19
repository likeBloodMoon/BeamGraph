"""Load a mod in BeamNG.drive and report what the game did with it.

Starts the game with a fresh, throw-away user folder (`-userpath`), so your own mods and settings are not
touched or loaded. Copies the mods you name into that folder, adds a small harness mod that starts a level,
spawns a vehicle with a config, records which parts the game chose, takes a screenshot and quits. Then it
reads the game log and prints the errors and warnings that mention your mod.

Usage:
  python scripts/ingame_test.py --mod path/to/mod_folder_or_zip [--mod ...]
      [--model covet] [--config vehicles/covet/my.pc] [--level gridmap_v2]
      [--expect-part covet_ballast] [--screenshot] [--out result.json] [--keep]

Exit code 0 when the game loaded the level (and the vehicle, if one was asked for), every --expect-part is
among the active parts, and the log has no error that mentions the mod. Reads the game folder, never writes
to it. Needs a running Steam client for the Steam version of the game.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import beamgraph  # noqa: E402  (install detection)

MODSCRIPT = """-- loads the BeamGraph test harness
setExtensionUnloadMode("bgtest_harness", "manual")
extensions.load("bgtest_harness")
"""

LOG_LINE = re.compile(r"^\s*([\d.]+)\|([DIWEA])\|([^|]*)\|\s?(.*)$")


def find_game(arg):
    if arg:
        return Path(arg)
    found = beamgraph.detect_install()
    if not found:
        sys.exit("game folder not found; pass --game")
    return Path(found)


def place_mod(src: Path, mods_dir: Path):
    """Copy a mod folder to mods/unpacked/<name>/, or a zip to mods/<name>.zip."""
    if src.is_dir():
        dst = mods_dir / "unpacked" / src.name.lower().replace(" ", "_")
        shutil.copytree(src, dst)
        return dst.name
    if src.suffix.lower() == ".zip":
        zipfile.ZipFile(src).testzip()
        shutil.copy2(src, mods_dir / src.name.lower())
        return src.stem.lower()
    sys.exit(f"not a folder or zip: {src}")


def build_harness(mods_dir: Path, job: dict):
    root = mods_dir / "unpacked" / "bgtest_harness"
    (root / "lua/ge/extensions/bgtest").mkdir(parents=True)
    shutil.copy2(HERE / "ingame" / "harness.lua", root / "lua/ge/extensions/bgtest/harness.lua")
    (root / "scripts/bgtest_harness").mkdir(parents=True)
    (root / "scripts/bgtest_harness/modScript.lua").write_text(MODSCRIPT, encoding="utf-8")
    (root / "bgtest").mkdir()
    (root / "bgtest/job.json").write_text(json.dumps(job, indent=1), encoding="utf-8")


def read_log(log: Path):
    out = []
    if not log.exists():
        return out
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        m = LOG_LINE.match(line)
        if m:
            out.append({"t": float(m.group(1)), "level": m.group(2), "src": m.group(3), "msg": m.group(4)})
    return out


# engine noise seen on a clean run with no mods (0.41.0.0); not caused by a mod
NOISE = re.compile(r"UNFREED ALLOCATION|maximum of \d+ logs was reached|D3D12MA|steam_api|EOS|telemetry", re.I)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mod", action="append", default=[], help="mod folder or zip (repeatable)")
    ap.add_argument("--model", help="vehicle folder name to spawn, e.g. covet")
    ap.add_argument("--config", help="config path in the game's file system, e.g. vehicles/covet/my.pc")
    ap.add_argument("--level", default="gridmap_v2")
    ap.add_argument("--spawn", action="append", default=[], metavar="MODEL:CONFIG",
                    help="spawn several vehicles one after another in one game start (repeatable)")
    ap.add_argument("--full-log", action="store_true", help="put every parsed log line in the result")
    ap.add_argument("--expect-part", action="append", default=[], help="part name that must be active")
    ap.add_argument("--match", action="append", default=[], help="extra text that marks a log line as the mod's")
    ap.add_argument("--lua", help="GE Lua chunk run after the vehicle settles; its return value is recorded")
    ap.add_argument("--screenshot", action="store_true", help="save a screenshot next to the result")
    ap.add_argument("--game", help="game folder (default: detected)")
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--out", help="write the result JSON here")
    ap.add_argument("--keep", action="store_true", help="keep the temporary user folder")
    ap.add_argument("--keep-open", action="store_true", help="leave the game running after the test")
    a = ap.parse_args(argv)

    game = find_game(a.game)
    exe = game / "Bin64" / "BeamNG.drive.x64.exe"
    if not exe.exists():
        sys.exit(f"no game executable at {exe}")

    work = Path(tempfile.mkdtemp(prefix="bgtest_"))
    user = work / "user"
    # the game uses <userpath>/current/ as the user folder
    cur = user / "current"
    mods_dir = cur / "mods"
    (mods_dir / "unpacked").mkdir(parents=True)
    names = [place_mod(Path(m).resolve(), mods_dir) for m in a.mod]
    shot = None
    job = {"name": ",".join(names) or "no-mod", "level": a.level, "model": a.model, "config": a.config,
           "timeout": a.timeout - 20, "keep_open": a.keep_open, "lua": a.lua}
    if a.spawn:
        job["spawns"] = [{"model": x.split(":", 1)[0], "config": (x.split(":", 1) + [None])[1] or None} for x in a.spawn]
    if a.screenshot:
        shot = "screenshots/bgtest"
        job["screenshot"] = shot
    build_harness(mods_dir, job)

    cmd = [str(exe), "-userpath", str(user), "-nouserpathcheck"]
    print("starting:", " ".join(cmd), flush=True)
    t0 = time.time()
    proc = subprocess.Popen(cmd, cwd=str(game))
    result_file = None
    while time.time() - t0 < a.timeout:
        if proc.poll() is not None:
            break
        cands = list(user.rglob("bgtest_result.json"))
        if cands and not a.keep_open:
            result_file = cands[0]
            # give the game a moment to quit by itself
            try:
                proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                proc.kill()
            break
        if cands and a.keep_open:
            result_file = cands[0]
            break
        time.sleep(2)
    else:
        proc.kill()
    if not result_file:
        cands = list(user.rglob("bgtest_result.json"))
        result_file = cands[0] if cands else None

    res = json.loads(result_file.read_text(encoding="utf-8")) if result_file else {"ok": False, "reason": "no result file (game did not finish)"}
    logs = sorted(user.rglob("beamng.log"))
    lines = read_log(logs[0]) if logs else []
    marks = [n for n in names if n != "bgtest_harness"] + a.match
    marks = [m.lower() for m in marks if m]
    mod_lines = [l for l in lines if l["level"] in "EW" and not NOISE.search(l["msg"])
                 and any(m in (l["msg"] + l["src"]).lower() for m in marks)]
    other_errors = [l for l in lines if l["level"] == "E" and l not in mod_lines and not NOISE.search(l["msg"])]
    res["log_mod_lines"] = mod_lines
    res["log_other_errors"] = other_errors[:50]
    res["seconds"] = round(time.time() - t0, 1)
    if a.full_log:
        res["log_all"] = lines
    active = {p.rstrip("/").rsplit("/", 1)[-1] for p in ((res.get("vehicle") or {}).get("activeParts") or [])}
    res["missing_parts"] = [p for p in a.expect_part if p not in active]
    passed = bool(res.get("ok")) and not res["missing_parts"] and not any(l["level"] == "E" for l in mod_lines)
    if a.model and not res.get("vehicle"):
        passed = False
    res["passed"] = passed
    if shot:
        pngs = sorted(p for p in user.rglob("bgtest*") if p.suffix.lower() in (".png", ".jpg"))
        if pngs and a.out:
            dst = Path(a.out).with_suffix(".png")
            shutil.copy2(pngs[0], dst)
            res["screenshot_file"] = str(dst)
    text = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    v = res.get("vehicle") or {}
    print(f"passed={passed} ok={res.get('ok')} reason={res.get('reason')} seconds={res['seconds']}")
    if v:
        print(f"vehicle {v.get('vehicleDirectory')} nodes={v.get('nodes')} beams={v.get('beams')} parts={len(v.get('activeParts') or [])}")
    for p in res["missing_parts"]:
        print("MISSING PART:", p)
    for l in mod_lines:
        print(f"LOG {l['level']} {l['src']}: {l['msg'][:300]}")
    if a.keep:
        print("user folder kept at", user)
    else:
        shutil.rmtree(work, ignore_errors=True)
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
