#!/usr/bin/env python3
"""Check that every tracked file falls under one of the licences in LICENSE.

The path rules below mirror the lists in LICENSE; change both together. Prints each file that matches
no rule (or two rules) and exits 1 if there is one.

    python scripts/check_licences.py [--list]

MIT licence.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTE_DIR = re.compile(r"^\d\d - [^/]+/")
STARTERS = "07 - Golden Starters/"

MIT_PREFIXES = ("scripts/", "agent-pack/", "web-quartz/", ".github/", ".obsidian/", "examples/",
                "eval/faults/", "eval/input/")
MIT_FILES = {".gitattributes", ".gitignore", "LICENSE"}
CC_PREFIXES = ("dist/", "sources/", "images/", "docs/images/")
CC_FILES = {"README.md", "CHANGELOG.md", "ROADMAP.md", "CONTRIBUTING.md"}


def licence_for(path: str) -> list[str]:
    """Licences whose rules match a repository-relative path (forward slashes)."""
    found = []
    is_note = NOTE_DIR.match(path) is not None
    is_starter_file = path.startswith(STARTERS) and not path.endswith(".md")
    if (path in MIT_FILES or path.startswith(MIT_PREFIXES) or is_starter_file
            or (path.startswith("eval/") and path.count("/") == 1 and path.endswith(".py"))):
        found.append("MIT")
    if (path in CC_FILES or path.startswith(CC_PREFIXES)
            or (is_note and not is_starter_file and path.endswith((".md", ".canvas", ".png", ".svg")))
            or (path.startswith("eval/") and path.count("/") == 1 and path.endswith((".md", ".json")))):
        found.append("CC BY-SA 4.0")
    return found


def tracked() -> list[str]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return out.splitlines()


def problems(paths) -> list[str]:
    out = []
    for p in paths:
        lic = licence_for(p)
        if len(lic) != 1:
            out.append(f"{p}: {'no licence rule' if not lic else 'matches ' + ' and '.join(lic)}")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--list", action="store_true", help="print every file with its licence")
    a = ap.parse_args(argv)
    paths = tracked()
    if a.list:
        for p in paths:
            print(f"{'/'.join(licence_for(p)) or '?':14} {p}")
    bad = problems(paths)
    for b in bad:
        print("[!] " + b)
    counts = Counter(licence_for(p)[0] for p in paths if len(licence_for(p)) == 1)
    print(f"[{'OK' if not bad else 'FAIL'}] {len(paths)} files: " + ", ".join(f"{v} {k}" for k, v in sorted(counts.items())))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
