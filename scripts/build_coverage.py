#!/usr/bin/env python3
"""Write the coverage table in README.md: how much of BeamGraph has evidence behind it.

Counts rules by evidence (from sources/rules.json and the claims, as build_rules.py tags them), notes that
were checked claim by claim, and claims by status. The table sits between two markers in README.md.

    python scripts/build_coverage.py [--check]

MIT licence.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_rules  # noqa: E402

README = ROOT / "README.md"
START, END = "<!-- beamgraph:coverage:start -->", "<!-- beamgraph:coverage:end -->"
SKIP_DIRS = {"_ref", "dist", "node_modules", "web-quartz", "agent-pack", "eval", "examples", "docs", "sources",
             "scripts", "99 - Templates & Canvases", ".github", ".obsidian", ".claude"}
GENERATED = {"Verification Ledger", "Install Cross-Check List", "Rule Index", "index", "Note Template"}


def vault_notes() -> list[Path]:
    out = []
    for p in ROOT.rglob("*.md"):
        rel = p.relative_to(ROOT)
        if len(rel.parts) < 2 or rel.parts[0] in SKIP_DIRS or p.stem in GENERATED:
            continue
        out.append(p)
    return out


def pct(a: int, b: int) -> str:
    if not b:
        return "-"
    return "under 1 %" if 0 < a and 100 * a / b < 1 else f"{round(100 * a / b)} %"


def table() -> str:
    claims = build_rules.load_claims()
    rules = build_rules.load_rules()["rules"]
    tags = Counter(build_rules.evidence(r, claims) for r in rules)
    checked_rules = sum(n for t, n in tags.items() if t not in ("heuristic", "policy"))
    game_rules = len(rules) - tags["policy"]
    notes = vault_notes()
    noted = {c.get("note", "").replace("\\", "/") for c in claims.values()}
    with_claims = sum(1 for p in notes if p.relative_to(ROOT).as_posix() in noted)
    status = Counter(c.get("status") for c in claims.values())
    checkable = len(claims) - status["advice"]
    install = sum(1 for c in claims.values() if c.get("source_type") == "install")
    rows = [
        ("Rules about the game with a confirmed source", f"{checked_rules} of {game_rules}", pct(checked_rules, game_rules)),
        ("Rules about the game confirmed in a game install", f"{tags['install'] + tags['docs+install']} of {game_rules}",
         pct(tags["install"] + tags["docs+install"], game_rules)),
        ("Rules that are heuristics (no confirmed source)", f"{tags['heuristic']} of {game_rules}", pct(tags["heuristic"], game_rules)),
        ("Notes checked claim by claim", f"{with_claims} of {len(notes)}", pct(with_claims, len(notes))),
        ("Claims confirmed as written", f"{status['confirmed']} of {checkable}", pct(status["confirmed"], checkable)),
        ("Claims corrected after the check (partly right, contradicted, outdated)",
         f"{status['partly'] + status['contradicted'] + status['outdated']} of {checkable}",
         pct(status["partly"] + status["contradicted"] + status["outdated"], checkable)),
        ("Claims with no source found", f"{status['unverified']} of {checkable}", pct(status["unverified"], checkable)),
        ("Claims measured in a game install", f"{install} of {len(claims)}", pct(install, len(claims))),
    ]
    lines = [START, "| What | Count | Share |", "| :--- | ---: | ---: |"]
    lines += [f"| {a} | {b} | {c} |" for a, b, c in rows]
    lines.append(END)
    return "\n".join(lines)


def main() -> int:
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print("[FAIL] coverage markers missing in README.md")
        return 1
    new = text[:text.index(START)] + table() + text[text.index(END) + len(END):]
    if "--check" in sys.argv:
        if new != text:
            print("[FAIL] README coverage table is out of date; run scripts/build_coverage.py")
            return 1
        print("[OK] README coverage table up to date")
        return 0
    README.write_text(new, encoding="utf-8", newline="\n")
    print("[OK] README coverage table written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
