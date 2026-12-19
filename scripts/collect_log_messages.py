#!/usr/bin/env python3
"""Record the real log messages BeamNG.drive writes for common mod mistakes.

Loads every deliberately broken mod in `eval/faults/` (one mistake each, listed in `eval/faults/faults.json`)
in one game start with the in-game harness, spawns the vehicle configs that need it one after another, and
writes the error and warning lines that each mistake caused to `sources/log-messages/<game version>.json`.
`scripts/build_log_lookup.py` turns that file into the note "Why Is It Broken? (Log Messages)".

    python scripts/collect_log_messages.py [--only v01,v02] [--keep]

Paths in messages are shortened: the throw-away user folder becomes `<user folder>`. MIT licence.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import ingame_test  # noqa: E402

FAULTS = ROOT / "eval" / "faults"
OUT = ROOT / "sources" / "log-messages"
# lines a clean run with no mods also has (game 0.41.0.0, harness run without any mod)
BASE_NOISE = re.compile(r"online service provider|NGX init failed|track_builder_pieces|UNFREED ALLOCATION|"
                        r"maximum of \d+ logs|D3D12MA|bgtest|extension is quite slow", re.I)


# Lua table dumps that follow some errors ("key = value," lines, braces); their order changes between runs
DUMP = re.compile(r"^\s*([{}],?|[\w\[\]\"'()* ]+ = .*)$")


def clean(msg: str) -> str:
    msg = re.sub(r"[A-Za-z]:[\\/][^ \"']*?bgtest_[^\\/]+[\\/]user[\\/]current[\\/]?", "<user folder>/", msg)
    msg = re.sub(r"[A-Za-z]:[\\/]Users[\\/][^\\/ ]+", "<home>", msg)
    msg = re.sub(r"0x[0-9a-fA-F]{6,}", "0x…", msg)
    return msg.strip()


def segments(lines):
    """Split the log at the harness's 'spawn <model> <config>' lines: config -> lines until the next spawn."""
    seg, cur = {}, None
    for l in lines:
        m = re.match(r"spawn (\S+) (\S+)", l["msg"]) if l["src"].endswith("bgtest") else None
        if m:
            cur = m.group(2)
            seg[cur] = []
            continue
        if cur:
            seg[cur].append(l)
    return seg


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="comma-separated fault ids")
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args()
    spec = json.loads((FAULTS / "faults.json").read_text(encoding="utf-8"))
    faults = spec["faults"]
    if a.only:
        want = set(a.only.split(","))
        faults = [f for f in faults if f["id"] in want]
    args = []
    for f in faults:
        args += ["--mod", str(FAULTS / f["mod"])]
        if f.get("spawn"):
            args += ["--spawn", ":".join(f["spawn"])]
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "r.json"
        args += ["--full-log", "--out", str(out), "--timeout", str(150 + 40 * len(faults))]
        if a.keep:
            args.append("--keep")
        ingame_test.main(args)
        res = json.loads(out.read_text(encoding="utf-8"))
    # A line that names no fault but follows one that does, from the same source, belongs to that fault
    # (for example the "JSON decoding error" line after "unable to decode JSON: .../bgfault_v13.jbeam").
    prev_ids, prev_src = [], None
    for l in res.get("log_all", []):
        ids = re.findall(r"bgfault_(\w\d\d)\b", l["msg"] + l["src"])
        if not ids and prev_ids and l["src"] == prev_src and l["level"] in "EW":
            l["msg"] += f"  [bgfault_{prev_ids[0]}]"
            l["inherited"] = True
        prev_ids, prev_src = (ids or (prev_ids if l["src"] == prev_src else [])), l["src"]
    lines = [l for l in res.get("log_all", []) if l["level"] in "EW" or "bgtest" in l["src"]]
    seg = segments(res.get("log_all", []))
    spawned = {s.get("config"): s for s in res.get("spawns", []) or []}
    records = []
    for f in faults:
        marks = [m.lower() for m in f["match"]]
        hits = [l for l in lines if l["level"] in "EW" and any(m in (l["msg"] + l["src"]).lower() for m in marks)]
        if f.get("spawn"):
            cfg = f["spawn"][1]
            for l in seg.get(cfg, []):
                other = re.findall(r"bgfault_(\w\d\d)\b", l["msg"] + l["src"])
                if other and f["id"] not in other:
                    continue  # the first spawn parses every part of the car, so other faults' lines land here
                if l["level"] in "EW" and not BASE_NOISE.search(l["msg"]) and l not in hits:
                    hits.append(l)
            s = spawned.get(cfg) or {}
            v = s.get("vehicle") or {}
            loaded = v.get("partConfigFilename") == cfg
            parts = {p.rstrip("/").rsplit("/", 1)[-1] for p in v.get("activeParts") or []}
            outcome = {"config_loaded": loaded, "part_active": (f"bgfault_{f['id']}" in parts) if loaded else False,
                       "nodes": v.get("nodes") if loaded else None}
        else:
            outcome = {}
        seen, msgs, dumped = set(), [], 0
        for l in hits:
            if DUMP.match(l["msg"]):
                dumped += 1
                continue
            key = (l["level"], l["src"], clean(l["msg"]))
            if key in seen or BASE_NOISE.search(l["msg"]):
                continue
            seen.add(key)
            msg = re.sub(r"  \[bgfault_\w\d\d\]$", "", l["msg"]) if l.get("inherited") else l["msg"]
            msgs.append({"level": l["level"], "source": l["src"], "message": clean(msg)[:600]})
        records.append({"id": f["id"], "title": f["title"], "messages": msgs[:12], "dump_lines": dumped,
                        "outcome": outcome})
        print(f"{f['id']}: {len(msgs)} message(s) {outcome}")
    OUT.mkdir(parents=True, exist_ok=True)
    gv = res.get("game_version") or spec.get("game_version")
    data = {"game_version": spec.get("game_version"), "game_version_reported": gv,
            "method": "scripts/collect_log_messages.py: each mod in eval/faults/ loaded in one game start with a "
                      "fresh user folder; vehicle faults spawned on the Covet one after another on gridmap_v2",
            "records": records}
    dst = OUT / f"{spec.get('game_version')}.json"
    if a.only and dst.exists():
        old = json.loads(dst.read_text(encoding="utf-8"))
        keep = {r["id"]: r for r in old.get("records", [])}
        keep.update({r["id"]: r for r in records})
        data["records"] = [keep[k] for k in sorted(keep)]
    dst.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    print("[OK] wrote", dst.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
