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


class Session:
    """One game start for many jobs. The harness runs in session mode and waits for /bgtest/next.json.

        with Session([mod_a, mod_b]) as ses:
            r1 = ses.run({"level": "gridmap_v2", "model": "covet", "config": "vehicles/covet/a.pc"})
            ses.update_mod(mod_a)          # copy changed files; the game reads mods/unpacked/ live
            r2 = ses.run({...})            # same level: no reload, the vehicle is spawned again

    Each result has the harness fields plus log_all (the log lines written during that job) and
    log_mod_lines (warnings and errors that name a mod or a --match text).
    """

    def __init__(self, mods=(), game=None, match=(), start_timeout=300):
        self.game = find_game(game)
        self.exe = self.game / "Bin64" / "BeamNG.drive.x64.exe"
        self.work = Path(tempfile.mkdtemp(prefix="bgsession_"))
        self.user = self.work / "user"
        self.cur = self.user / "current"
        self.mods_dir = self.cur / "mods"
        (self.mods_dir / "unpacked").mkdir(parents=True)
        self.names = [place_mod(Path(m).resolve(), self.mods_dir) for m in mods]
        self.match = [m.lower() for m in list(match) + self.names if m]
        build_harness(self.mods_dir, {"serve": True, "name": "session"})
        self.next_id = 0
        self.log_seen = 0
        self.proc = None
        self.start_timeout = start_timeout
        self.starts = 0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def _start(self):
        cmd = [str(self.exe), "-userpath", str(self.user), "-nouserpathcheck"]
        print("starting (session):", " ".join(cmd), flush=True)
        self.proc = subprocess.Popen(cmd, cwd=str(self.game))
        self.starts += 1

    def update_mod(self, src):
        """Copy a mod folder's files over its copy in mods/unpacked/ (the game sees the change live)."""
        src = Path(src).resolve()
        dst = self.mods_dir / "unpacked" / src.name.lower().replace(" ", "_")
        shutil.copytree(src, dst, dirs_exist_ok=True)

    def _log_lines(self):
        logs = sorted(self.user.rglob("beamng.log"))
        return read_log(logs[0]) if logs else []

    def run(self, job: dict, timeout=300):
        if self.proc is None or self.proc.poll() is not None:
            self._start()
        self.next_id += 1
        job = dict(job, id=self.next_id, timeout=timeout - 20)
        if job.get("spawns"):
            job["spawns"] = [s if isinstance(s, dict) else {"model": s.split(":", 1)[0], "config": (s.split(":", 1) + [None])[1]}
                             for s in job["spawns"]]
        (self.cur / "bgtest").mkdir(exist_ok=True)
        tmp = self.cur / "bgtest" / "next.tmp"
        tmp.write_text(json.dumps(job), encoding="utf-8")
        os.replace(tmp, self.cur / "bgtest" / "next.json")
        res_path = self.cur / f"bgtest_result_{self.next_id}.json"
        t0 = time.time()
        while time.time() - t0 < timeout + (self.start_timeout if self.next_id == 1 else 0):
            if res_path.exists():
                time.sleep(0.5)
                break
            if self.proc.poll() is not None:
                break
            time.sleep(1)
        res = json.loads(res_path.read_text(encoding="utf-8")) if res_path.exists() else {"ok": False, "reason": "no result (game closed or timed out)"}
        lines = self._log_lines()
        new, self.log_seen = lines[self.log_seen:], len(lines)
        marks = self.match + [m.lower() for m in job.get("match", [])]
        res["log_all"] = new
        res["log_mod_lines"] = [l for l in new if l["level"] in "EW" and not NOISE.search(l["msg"])
                                and any(m in (l["msg"] + l["src"]).lower() for m in marks)]
        res["log_other_errors"] = [l for l in new if l["level"] == "E" and l not in res["log_mod_lines"]
                                   and not NOISE.search(l["msg"])][:50]
        res["seconds"] = round(time.time() - t0, 1)
        res["game_starts"] = self.starts
        return res

    def close(self):
        if self.proc and self.proc.poll() is None:
            (self.cur / "bgtest").mkdir(exist_ok=True)
            (self.cur / "bgtest" / "next.json").write_text('{"quit": true}', encoding="utf-8")
            try:
                self.proc.wait(timeout=60)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        shutil.rmtree(self.work, ignore_errors=True)


def run_starter_tests(modules, outs=None, timeout=600, extra=None):
    """Build each test module's mod (module.build_mod), load them all in one Session, run module.job()
    for each and write module.evaluate()'s report. Used by the scripts/test_*_ingame.py starter tests."""
    outs = outs or {}
    reports = []
    with tempfile.TemporaryDirectory() as td:
        infos, paths = {}, []
        for m in modules:
            d = Path(td) / m.MOD_NAME
            infos[m.MOD_NAME] = m.build_mod(d)
            paths.append(d)
        with Session(paths) as ses:
            for m in modules:
                res = ses.run(m.job(infos[m.MOD_NAME]), timeout=timeout)
                rep = m.evaluate(res, infos[m.MOD_NAME])
                rep["seconds"], rep["game_starts"] = res.get("seconds"), res.get("game_starts")
                out = Path(outs.get(m.MOD_NAME) or m.OUT)
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(json.dumps(rep, indent=1), encoding="utf-8")
                print(f"{'[OK]' if rep['ok'] else '[FAIL]'} {m.MOD_NAME} ({rep['seconds']} s) -> {out}")
                for k, v in rep["checks"].items():
                    print(f"    {k}: {v}")
                for l in rep.get("log", [])[:10]:
                    print("     ", l[:200])
                reports.append(rep)
            if extra:
                rep = extra(ses, {m.MOD_NAME: Path(td) / m.MOD_NAME for m in modules}, infos)
                print(f"{'[OK]' if rep['ok'] else '[FAIL]'} {rep['name']}")
                for k, v in rep["checks"].items():
                    print(f"    {k}: {v}")
                reports.append(rep)
    return 0 if all(r["ok"] for r in reports) else 1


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
