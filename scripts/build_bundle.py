#!/usr/bin/env python3
"""
BeamGraph Single-File Bundle Builder (v1.7.0-beta)
Compiles the Obsidian Vault notes into one portable Markdown handbook inside
`dist/BeamGraph-v1.7.0-beta-SingleFile.md` for mobile Obsidian readers and LLM uploads.

Usage:
    python scripts/build_bundle.py
"""

import re
from pathlib import Path

SECTION_DIRS = [
    "00 - Start Here",
    "01 - 3D & Collada Pipeline",
    "02 - JBeam & Physics",
    "03 - Materials & Textures",
    "04 - Configs, Lua & Gameplay",
    "05 - Levels & World Editor",
    "06 - Repair, Migration & Troubleshooting",
    "07 - Golden Starters",
    "08 - QA & Dogfood Test Report",
    "09 - Sources & Verification",
    "10 - Script Mods & Protocols",
    "11 - UI & HUD Apps",
    "12 - Publishing & Support",
]


# Generated tables that would triple the bundle size; each note already carries its own sources block.
BUNDLE_SKIP = {"Verification Ledger.md", "Install Cross-Check List.md", "What Official Content Uses (game 0.40.6.0).md"}


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5 :].lstrip()
    return text.lstrip()


def main() -> None:
    vault_root = Path(__file__).resolve().parent.parent
    dist_dir = vault_root / "dist"
    dist_dir.mkdir(exist_ok=True)
    out_file = dist_dir / "BeamGraph-v1.7.0-beta-SingleFile.md"

    parts: list[str] = [
        "---",
        "title: BeamGraph v1.7.0-beta — Complete Offline Handbook",
        "sources_checked: 2026-12-12",
        "---",
        "",
        "# BeamGraph v1.7.0-beta — Complete BeamNG.drive Modding Handbook",
        "",
        "> Single-file compilation of the entire **BeamGraph** Obsidian Vault for phone reading and AI coding context.",
        "",
        "---",
        "",
    ]

    note_count = 0
    for sec in SECTION_DIRS:
        sec_path = vault_root / sec
        if not sec_path.exists():
            continue
        md_files = sorted(sec_path.glob("*.md"), key=lambda p: (0 if p.name == "index.md" else 1, p.name))
        if not md_files:
            continue
        parts.append(f"\n# Section: {sec}\n")
        for md in md_files:
            if md.name in BUNDLE_SKIP:
                continue
            body = strip_frontmatter(md.read_text(encoding="utf-8"))
            # Convert top-level H1 inside individual notes to H2 for clean outline hierarchy
            body = re.sub(r"(?m)^# ", "## ", body)
            # Strip wikilink brackets to readable bold references in single-file mode
            body = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: f"**{m.group(2) or m.group(1)}**", body)
            parts.append(body.rstrip() + "\n\n---\n")
            note_count += 1

    out_file.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")
    print(f"[OK] Bundled {note_count} notes -> {out_file} ({out_file.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
