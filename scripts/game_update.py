#!/usr/bin/env python3
"""The game-update routine: run it after every BeamNG.drive release.

    python scripts/game_update.py [--game PATH] [--no-ingame] [--no-lint] [--write-summary]

Steps, in order:
  1. Snapshot the current index (`_ref/`), if there is one, so the old version can be compared.
  2. Re-extract the index from the installed game.
  3. Snapshot the new index and diff it against the previous snapshot (`beamgraph.py diff`).
  4. Re-check the rules (`verify-rules`) and lint the official vehicles (`lint-vanilla`).
  5. Load the three walkthrough mods in the game, run the starter tests and the live reload check
     (`test_ingame_all.py`, one game start), and re-record the log messages of the broken mods in
     `eval/faults/` (skip with --no-ingame; needs the game to start, about 15 minutes).
  6. Write a report to `_ref/updates/<version>.md`, with a checklist of what a person still has to do:
     read the patch notes, update claims and notes, and publish a "what changed for modders" note.

Only `_ref/` (gitignored) is written, plus `sources/log-messages/` in step 5 and, with --write-summary,
`sources/install-checks/<version>.json` (counts only). The game folder is only read. MIT licence.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
import game_diff  # noqa: E402

PATCH_NOTES = "https://www.beamng.com/game/news/"
WALKTHROUGHS = [
    ("first_config", "covet", "vehicles/covet/myfirst_config.pc", None),
    ("first_part", "covet", "vehicles/covet/myfirst_weight.pc", "myfirst_covet_mod"),
    ("first_skin", "covet", "vehicles/covet/myfirst_skin.pc", "covet_skin_myfirst"),
]


def run(cmd: list[str], timeout: int = 3600) -> tuple[int, str]:
    print("$ " + " ".join(cmd[1:] if cmd[0] == sys.executable else cmd), flush=True)
    t = time.perf_counter()
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=timeout, env=env)
    out = (r.stdout or "") + (r.stderr or "")
    print(f"  exit {r.returncode} after {time.perf_counter() - t:.0f} s", flush=True)
    return r.returncode, out


def bg(*args: str) -> list[str]:
    return [sys.executable, str(SCRIPTS / "beamgraph.py"), *args]


def latest_snapshot(snaps: Path, exclude: Path | None = None) -> Path | None:
    files = [p for p in snaps.glob("*.json.gz") if p != exclude]
    return max(files, key=lambda p: p.stat().st_mtime) if files else None


def walkthrough_checks() -> list[dict]:
    """All three walkthrough configs in one game start."""
    out_file = ROOT / "_ref" / "updates" / "walkthroughs.json"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    args = [sys.executable, str(SCRIPTS / "ingame_test.py"), "--out", str(out_file), "--timeout", "600"]
    for folder, _, _, _ in WALKTHROUGHS:
        args += ["--mod", str(ROOT / "examples" / "walkthroughs" / folder)]
    for _, model, cfg, _ in WALKTHROUGHS:
        args += ["--spawn", f"{model}:{cfg}"]
    code, _ = run(args, timeout=900)
    if not out_file.exists():
        return [{"walkthrough": w[0], "ok": False, "why": f"no result (exit {code})"} for w in WALKTHROUGHS]
    res = json.loads(out_file.read_text(encoding="utf-8"))
    spawned = {s.get("config"): s for s in res.get("spawns") or []}
    checks = []
    for folder, _, cfg, part in WALKTHROUGHS:
        v = (spawned.get(cfg) or {}).get("vehicle") or {}
        loaded = v.get("partConfigFilename") == cfg
        parts = {p.rstrip("/").rsplit("/", 1)[-1] for p in v.get("activeParts") or []}
        ok = loaded and (part is None or part in parts)
        checks.append({"walkthrough": folder, "ok": ok, "config_loaded": loaded,
                       "part_active": None if part is None else part in parts, "nodes": v.get("nodes")})
    return checks


STARTER_REPORTS = ("starters-ingame.json", "level-starter-ingame.json", "flowgraph-starter-ingame.json",
                   "ui-starters-ingame.json", "live-reload-ingame.json")


def starter_checks() -> dict:
    """Vehicle, level and Flowgraph starters plus live reload, in one game start (test_ingame_all.py)."""
    code, _ = run([sys.executable, str(SCRIPTS / "test_ingame_all.py")], timeout=1200)
    out = {"exit": code}
    for name in STARTER_REPORTS:
        f = ROOT / "_ref" / name
        rep = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
        out[name.replace("-ingame.json", "")] = {"ok": bool(rep.get("ok")),
                                                  "failed": [k for k, v in (rep.get("checks") or {}).items() if v is False]}
    return out


def log_message_change(before: dict | None, after: dict | None) -> list[str]:
    if not before or not after:
        return []
    import re
    num = re.compile(r"0x\S+|\d+(\.\d+)?")  # addresses, timings and counts change between runs

    def key(r):
        return {num.sub("#", m["message"]) for m in r["messages"]}
    b = {r["id"]: key(r) for r in before.get("records", [])}
    changed = []
    for r in after.get("records", []):
        if b.get(r["id"]) != key(r):
            changed.append(f"{r['id']} ({r['title']})")
    return changed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--game", help="game folder (default: detected)")
    ap.add_argument("--no-ingame", action="store_true", help="skip step 5 (starting the game)")
    ap.add_argument("--no-lint", action="store_true", help="skip lint-vanilla (about a minute)")
    ap.add_argument("--write-summary", action="store_true",
                    help="also write sources/install-checks/<version>.json (counts only) if it does not exist")
    a = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ref = ROOT / "_ref"
    snaps = ref / "snapshots"
    report = {"started": dt.datetime.now().isoformat(timespec="seconds"), "steps": {}}

    # 1. snapshot the index we have now
    old_snap = None
    if (ref / "manifest.json").exists():
        old_snap = game_diff.write_snapshot(ref)
        print(f"[1] previous index saved as {old_snap.name}")
    else:
        old_snap = latest_snapshot(snaps)
        print("[1] no index yet" + (f"; will compare with {old_snap.name}" if old_snap else ""))
    old_data = game_diff.load(old_snap) if old_snap else None

    # 2. re-extract
    code, out = run(bg("extract", "--quiet", *(["--game", a.game] if a.game else [])))
    print("\n".join(l for l in out.splitlines() if l.startswith(("[OK]", "[!]"))))
    if code:
        print(out[-2000:])
        return code
    manifest = json.loads((ref / "manifest.json").read_text(encoding="utf-8"))
    version = manifest["game_version"]
    report["game_version"] = version
    report["steps"]["extract"] = {"vehicles": len(manifest["vehicles"]), "archives": manifest["archives"],
                                  "parse_errors": len(manifest["parse_errors"])}

    # 3. snapshot and diff
    new_snap = game_diff.write_snapshot(ref)
    # when the version did not change, both snapshots have one file name; the old one is still in memory
    d = game_diff.diff(old_data, game_diff.load(new_snap)) if old_data else None
    diff_text = game_diff.render(d) if d else "No earlier snapshot to compare with. Next time this step will show the changes."
    report["steps"]["diff"] = d["totals"] if d else None
    print("[3] " + diff_text.replace("\n", "\n    "))

    # 4. rules and official vehicles
    code, out = run(bg("verify-rules"))
    rc = json.loads((ref / "rule-check.json").read_text(encoding="utf-8"))
    fails = [r["rule"] for r in rc if r.get("verdict") not in ("HOLDS", "OK", "PASS")]
    report["steps"]["verify_rules"] = {"total": len(rc), "hold": len(rc) - len(fails), "not_holding": fails}
    if not a.no_lint:
        code, out = run(bg("lint-vanilla", *(["--game", a.game] if a.game else [])))
        lv = json.loads((ref / "lint-vanilla.json").read_text(encoding="utf-8"))["totals"]
        report["steps"]["lint_vanilla"] = lv

    # 5. in game
    if not a.no_ingame:
        report["steps"]["walkthroughs"] = walkthrough_checks()
        report["steps"]["starters"] = starter_checks()
        lm = ROOT / "sources" / "log-messages" / f"{version}.json"
        prev = sorted((ROOT / "sources" / "log-messages").glob("*.json"))
        before = json.loads(prev[-1].read_text(encoding="utf-8")) if prev else None
        code, out = run([sys.executable, str(SCRIPTS / "collect_log_messages.py")], timeout=1500)
        # collect_log_messages names its output after eval/faults/faults.json's game_version
        after_file = max((ROOT / "sources" / "log-messages").glob("*.json"), key=lambda p: p.stat().st_mtime)
        after = json.loads(after_file.read_text(encoding="utf-8"))
        report["steps"]["log_messages"] = {"file": after_file.name, "exit": code,
                                           "changed": log_message_change(before, after),
                                           "note": None if after_file == lm else
                                           f"set game_version in eval/faults/faults.json to {version} so the file is named after it"}

    # 6. report
    upd = ref / "updates"
    upd.mkdir(parents=True, exist_ok=True)
    (upd / f"{version}.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    s = report["steps"]
    lines = [f"# Game update report: {version}", "", f"Run on {report['started']}.", "",
             "## What the tools found", "", "```", diff_text, "```", "",
             f"Rules: {s['verify_rules']['hold']} of {s['verify_rules']['total']} hold."]
    if s["verify_rules"]["not_holding"]:
        lines += ["Not holding:"] + [f"- {r}" for r in s["verify_rules"]["not_holding"]]
    if "lint_vanilla" in s:
        t = s["lint_vanilla"]
        lines += ["", f"Official vehicles: {t['errors']} errors and {t['warnings']} warnings in {t['vehicles']} archives "
                      f"({t['error_free']} error-free)."]
    if "walkthroughs" in s:
        lines += ["", "Walkthroughs in game: " + ", ".join(f"{w['walkthrough']} {'ok' if w['ok'] else 'FAILED'}" for w in s["walkthroughs"])]
    if "starters" in s:
        st = {k: v for k, v in s["starters"].items() if k != "exit"}
        lines += ["", "Starters in game: " + ", ".join(f"{k} {'ok' if v['ok'] else 'FAILED (' + ', '.join(v['failed']) + ')'}"
                                                     for k, v in st.items())]
    if "log_messages" in s:
        ch = s["log_messages"]["changed"]
        lines += ["", "Log messages of the broken mods: " + (("changed for " + ", ".join(ch)) if ch else "unchanged")]
        if s["log_messages"]["note"]:
            lines.append(s["log_messages"]["note"])
    lines += ["", "## Still to do by hand", "",
              f"1. Read the release notes ({PATCH_NOTES}) and list what touches JBeam, Lua, materials, UI apps, levels or the World Editor.",
              "2. For each vehicle, slot type or section above that changed, find the notes and claims that name it and re-check them.",
              "3. Look at every rule that does not hold, and at any new kind of linter finding on official vehicles.",
              "4. If a walkthrough or a starter failed, fix it before anything else: beginners follow those first.",
              "5. Run `python scripts/build_log_lookup.py` if the log messages changed, then `build_sources.py` and `build_rules.py`.",
              f"6. Write the note \"What Changed for Modders ({version})\" from this report and the release notes, and link it from the index.",
              "7. Run the update with --write-summary once the numbers are final, so the counts are kept in sources/install-checks/."]
    md = upd / f"{version}.md"
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[6] report -> {md}")

    if a.write_summary:
        dst = ROOT / "sources" / "install-checks" / f"{version}.json"
        if dst.exists():
            print(f"[i] {dst.relative_to(ROOT)} exists; not overwritten")
        else:
            summary = {"game_version": version, "checked_on": report["started"][:10], "platform": sys.platform,
                       "tool_version": manifest.get("tool_version"), "extract": s["extract"],
                       "verify_rules": s["verify_rules"], "lint_vanilla": s.get("lint_vanilla"),
                       "diff_from_previous": s["diff"],
                       "note": "Counts from scripts/game_update.py. No game data: names of official content stay in _ref/."}
            dst.write_text(json.dumps(summary, indent=1), encoding="utf-8")
            print(f"[i] wrote {dst.relative_to(ROOT)}")
    bad = [w for w in s.get("walkthroughs", []) if not w["ok"]]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
