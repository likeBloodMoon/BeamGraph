#!/usr/bin/env python3
"""
BeamGraph Automated QA & Loop-Engineering Validator (v1.9.0-beta)
Checks:
  1. Zero broken [[wikilinks]] across all vault Markdown notes.
  2. Zero orphan vault notes (every note in 00-07 + 99 has >= 1 incoming or outgoing link).
  3. Valid JSON + existing file targets across all .obsidian/*.json and *.canvas diagrams.
  4. Valid strict JSON across Golden Starters (.materials.json, .pc, mcp-config) & JSONC check on .jbeam.
  5. Valid Cursor .mdc frontmatter (description, globs/alwaysApply) and SKILL.md frontmatter (name, description).
  6. Clean Python AST syntax on all scripts/*.py.

Usage:
    python scripts/validate_vault.py
"""

import ast
import json
import re
import sys
from pathlib import Path

VAULT_CONTENT_PREFIXES = (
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
    "99 - Templates & Canvases",
)


def strip_jsonc(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"(?m)^\s*//.*$", "", text)
    text = re.sub(r",(\s*[}\]])", r"\1", text)
    return text


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    errors: list[str] = []

    # 0. Reject leaked __pycache__ / .pyc artifacts and 0-byte files
    for p in root.rglob("*"):
        rel = p.relative_to(root).as_posix()
        if rel.startswith(("_ref/", "node_modules/", ".git/")):
            continue
        if p.name == "__pycache__" or p.suffix == ".pyc":
            errors.append(f"[LEAKED BYTECODE] {rel}")
        elif p.is_file() and p.stat().st_size == 0:
            errors.append(f"[EMPTY FILE] 0-byte file detected: {rel}")

    # Verify dist single-file bundle exists and is non-empty
    dist_bundle = root / "dist" / "BeamGraph-v1.9.0-beta-SingleFile.md"
    if not dist_bundle.exists() or dist_bundle.stat().st_size < 10000:
        errors.append("[MISSING/STALE BUNDLE] Run scripts/build_bundle.py to generate dist/BeamGraph-v1.9.0-beta-SingleFile.md")

    # Collect valid Obsidian link targets
    valid_targets: set[str] = set()
    vault_md_files: list[Path] = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel.startswith(("_ref/", "dist/", "node_modules/")):
            continue
        if p.suffix == ".md":
            valid_targets.add(p.stem)
            if rel.startswith(VAULT_CONTENT_PREFIXES):
                vault_md_files.append(p)
        elif p.suffix in (".canvas", ".svg", ".png", ".jpg"):
            valid_targets.add(p.name)

    # 1. Wikilinks + Orphan Detection
    incoming: dict[str, int] = {p.stem: 0 for p in vault_md_files}
    outgoing: dict[str, int] = {p.stem: 0 for p in vault_md_files}

    for md in vault_md_files:
        rel = md.relative_to(root).as_posix()
        raw = md.read_text(encoding="utf-8")
        # Require YAML frontmatter with type & system on all vault notes
        fm_match = re.match(r"^---\n(.*?)\n---\n", raw, flags=re.S)
        if not fm_match or "type:" not in fm_match.group(1) or "system:" not in fm_match.group(1):
            errors.append(f"[BAD NOTE FRONTMATTER] {rel} missing YAML type/system")
        cleaned = re.sub(r"```.*?```", "", raw, flags=re.S)
        cleaned = re.sub(r"`[^`]*`", "", cleaned)
        for target in re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", cleaned):
            if target.startswith("#"):
                # link to a heading on the same page
                heading = target[1:].strip().lower()
                if heading not in {h.strip().lower() for h in re.findall(r"^#+ (.*)$", raw, flags=re.M)}:
                    errors.append(f"[BROKEN LINK] {rel} -> [[{target}]] (no such heading)")
                continue
            target = target.split("#", 1)[0]
            if target not in valid_targets:
                errors.append(f"[BROKEN LINK] {rel} -> [[{target}]]")
            else:
                outgoing[md.stem] += 1
                if target in incoming:
                    incoming[target] += 1

    for stem in sorted(incoming):
        if stem == "index":
            continue
        if incoming[stem] == 0:
            errors.append(f"[ORPHAN NOTE] No incoming link to: {stem}")

    # 2. JSON, Canvas, .pc, .jbeam Validation
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel.startswith(("_ref/", "dist/", "node_modules/", "eval/faults/")):
            continue  # eval/faults/ holds mods that are broken on purpose
        if p.suffix in (".json", ".canvas", ".pc"):
            try:
                parsed = json.loads(p.read_text(encoding="utf-8"))
                if p.suffix == ".canvas":
                    node_ids = {n["id"] for n in parsed.get("nodes", [])}
                    for n in parsed.get("nodes", []):
                        if n.get("type") == "file":
                            target_path = root / n["file"]
                            if not target_path.exists():
                                errors.append(f"[CANVAS MISSING FILE] {rel} -> {n['file']}")
                    for e in parsed.get("edges", []):
                        if e["fromNode"] not in node_ids or e["toNode"] not in node_ids:
                            errors.append(f"[CANVAS BAD EDGE] {rel} -> {e['id']}")
            except Exception as exc:
                errors.append(f"[INVALID JSON] {rel}: {exc}")
        elif p.suffix == ".jbeam":
            try:
                json.loads(strip_jsonc(p.read_text(encoding="utf-8")))
            except Exception as exc:
                errors.append(f"[INVALID JBEAM JSONC] {rel}: {exc}")

    # 3. Cursor .mdc Frontmatter Validation
    for mdc in (root / "agent-pack" / ".cursor" / "rules").glob("*.mdc"):
        text = mdc.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
        if not m:
            errors.append(f"[BAD MDC FRONTMATTER] {mdc.name}")
            continue
        fm = m.group(1)
        if "description:" not in fm or "alwaysApply:" not in fm:
            errors.append(f"[INCOMPLETE MDC FRONTMATTER] {mdc.name}")

    # 4. Agent SKILL.md Frontmatter Validation
    for skill in (root / "agent-pack" / "skills").rglob("SKILL.md"):
        text = skill.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
        if not m or "name:" not in m.group(1) or "description:" not in m.group(1):
            errors.append(f"[BAD SKILL FRONTMATTER] {skill.relative_to(root).as_posix()}")

    # 5. Python Scripts AST Validation
    for py in (root / "scripts").glob("*.py"):
        try:
            ast.parse(py.read_text(encoding="utf-8"))
        except SyntaxError as exc:
            errors.append(f"[PYTHON SYNTAX ERROR] {py.name}: {exc}")

    print(f"Vault notes checked: {len(vault_md_files)}")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for err in errors:
            print("  -", err)
        sys.exit(1)
    print("ALL CHECKS PASSED (0 broken links, 0 orphans, valid JSON/Canvas/JBeam/MDC/Skills/Python).")


if __name__ == "__main__":
    main()
