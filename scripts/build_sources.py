#!/usr/bin/env python3
"""
BeamGraph Source Ledger Builder

Reads the claim-by-claim verification records in `sources/claims/*.json` and:
  1. writes `09 - Sources & Verification/Verification Ledger.md` (every checked claim, its status and source)
  2. writes `09 - Sources & Verification/Install Cross-Check List.md` (claims to test against a real install)
  3. injects a "Sources & verification status" block at the end of each vault note that has checked claims

Re-run after editing the JSON records:
    python scripts/build_sources.py
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAIMS_DIR = ROOT / "sources" / "claims"
OUT_DIR = ROOT / "09 - Sources & Verification"
START, END = "<!-- beamgraph:sources:start -->", "<!-- beamgraph:sources:end -->"
S_START, S_END = "<!-- beamgraph:status:start -->", "<!-- beamgraph:status:end -->"
VAULT_DIRS = ("01", "02", "03", "04", "05", "06", "07", "10", "11", "12")  # notes that make checkable statements

STATUS_ORDER = ["contradicted", "outdated", "partly", "unverified", "advice", "confirmed"]
STATUS_LABEL = {
    "confirmed": "Confirmed",
    "partly": "Partly right",
    "contradicted": "Contradicted",
    "outdated": "Outdated",
    "unverified": "No source found",
    "advice": "Advice (a recommendation, not a checkable fact)",
}
SOURCE_LABEL = {
    "official-docs": "official docs", "patch-notes": "patch notes", "staff-forum": "BeamNG staff (forum)",
    "community": "community", "official-github": "official GitHub repo", "none": "", None: "",
}


def esc(text) -> str:
    """Make free text safe inside a Markdown table cell and stop it creating wikilinks."""
    s = "" if text is None else str(text)
    s = s.replace("\n", " ").replace("|", "\\|").replace("[[", "[ [").replace("]]", "] ]")
    return s.strip()


EVIDENCE_STATUSES = {"confirmed", "partly", "contradicted", "outdated"}


def check_claims(claims_dir: Path = None, vault: Path = None) -> list[str]:
    """Return one message per broken claim record. A status that rests on evidence needs a source:
    an http(s) source_url, or for source_type install a source_section naming the file or test."""
    claims_dir = claims_dir or CLAIMS_DIR
    vault = vault or claims_dir.parent.parent
    errors, seen = [], {}
    for f in sorted(claims_dir.glob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except ValueError as e:
            errors.append(f"{f.name}: not valid JSON ({e})")
            continue
        if not isinstance(data.get("pages_consulted", []), list):
            errors.append(f"{f.name}: pages_consulted must be a list")
        for c in data.get("claims", []):
            cid = c.get("id") or "(no id)"
            where = f"{f.name} {cid}"
            if cid in seen:
                errors.append(f"{where}: id also used in {seen[cid]}")
            seen[cid] = f.name
            status, stype = c.get("status"), c.get("source_type")
            if status not in STATUS_LABEL:
                errors.append(f"{where}: unknown status {status!r}")
            if stype not in SOURCE_LABEL and stype != "install":
                errors.append(f"{where}: unknown source_type {stype!r}")
            if not str(c.get("claim") or "").strip() or not str(c.get("evidence") or "").strip():
                errors.append(f"{where}: claim and evidence must not be empty")
            if status in EVIDENCE_STATUSES:
                if stype == "install":
                    if not str(c.get("source_section") or "").strip():
                        errors.append(f"{where}: install claim needs source_section (file, test or archive path)")
                elif not str(c.get("source_url") or "").startswith(("http://", "https://")):
                    errors.append(f"{where}: status {status} needs an http(s) source_url")
            note = c.get("note")
            if note and not (vault / note).exists() and not (vault / f"{note}.md").exists():
                errors.append(f"{where}: note {note!r} not found")
    return errors


def load_claims() -> tuple[list[dict], list[dict], list[str]]:
    claims, pages, missing = [], [], []
    for f in sorted(CLAIMS_DIR.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        for c in data.get("claims", []):
            c = dict(c)
            c["fetched_on"] = data.get("fetched_on")
            c["status"] = c.get("status") if c.get("status") in STATUS_LABEL else "unverified"
            claims.append(c)
        pages += data.get("pages_consulted", [])
        missing += [f"{m}" for m in data.get("missing_topics", [])]
    return claims, pages, missing


def source_cell(c: dict) -> str:
    url = c.get("source_url")
    label = SOURCE_LABEL.get(c.get("source_type"), c.get("source_type") or "")
    if c.get("source_type") == "install":
        return f"game install: {esc(c.get('source_section') or 'content/vehicles')}"
    if not url:
        return "no link"
    sec = f" § {esc(c['source_section'])}" if c.get("source_section") else ""
    return f"[{label or 'source'}]({url}){sec}"


def note_block(claims: list[dict]) -> str:
    counts = Counter(c["status"] for c in claims)
    checked = claims[0].get("fetched_on") or "unknown date"
    summary = ", ".join(f"{counts[s]} {STATUS_LABEL[s].lower()}" for s in STATUS_ORDER if counts[s])
    lines = [START, "", "---", "", "## Sources & verification status", "",
             f"Checked claim by claim on {checked}: {summary}. "
             "Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].", ""]
    for status in STATUS_ORDER:
        group = [c for c in claims if c["status"] == status]
        if not group:
            continue
        lines.append(f"**{STATUS_LABEL[status]}**")
        lines.append("")
        for c in group:
            line = f"- {esc(c.get('claim'))}"
            if c.get("source_url") or c.get("source_type") == "install":
                line += f" ({source_cell(c)})"
            if c.get("source_type") == "install" and c.get("evidence"):
                line += f". Measured: {esc(c['evidence'])}"
            if status != "confirmed" and c.get("correction"):
                line += f". **Correction:** {esc(c['correction'])}"
            elif status == "unverified" and c.get("install_check"):
                line += f". Check in your install: {esc(c['install_check'])}"
            lines.append(line)
        lines.append("")
    lines.append(END)
    return "\n".join(lines)


def status_box(claims: list[dict]) -> str:
    """Short verification status shown under the note's title (Obsidian callout, also rendered by Quartz)."""
    if not claims:
        return "\n".join([S_START, "> [!note] Not checked claim by claim",
                           "> No statement on this page has been checked against a source yet. "
                           "See [[Verification Ledger]] for what has been.", S_END])
    counts = Counter(c["status"] for c in claims)
    dates = sorted({c.get("fetched_on") for c in claims if c.get("fetched_on")})
    when = dates[-1] if dates else "unknown date"
    checked = len(claims)
    fixed = counts["partly"] + counts["contradicted"] + counts["outdated"]
    parts = [f"{counts['confirmed']} confirmed"]
    if fixed:
        parts.append(f"{fixed} corrected after the check")
    if counts["advice"]:
        parts.append(f"{counts['advice']} advice")
    if counts["unverified"]:
        parts.append(f"{counts['unverified']} still without a source")
    kind = "warning" if counts["unverified"] else "success"
    installs = sum(1 for c in claims if c.get("source_type") == "install")
    extra = f" {installs} of them measured in a game install." if installs else ""
    word = "statement" if checked == 1 else "statements"
    return "\n".join([S_START, f"> [!{kind}] Checked: {checked} {word}, last on {when}",
                       f"> {', '.join(parts)}.{extra} Details in "
                       f"[[#Sources & verification status|the list at the end]].", S_END])


def inject_status(note_path: Path, box: str) -> None:
    """Put the status box right after the first '# ' heading (or replace the old one)."""
    text = note_path.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(S_START) + r".*?" + re.escape(S_END) + r"\n?", re.S)
    text = pattern.sub("", text)
    m = re.search(r"^# .*\n", text, re.M)
    if not m:
        return
    text = text[:m.end()] + "\n" + box + "\n\n" + text[m.end():].lstrip("\n")
    note_path.write_text(text, encoding="utf-8")


def inject(note_path: Path, block: str) -> None:
    text = note_path.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if pattern.search(text):
        text = pattern.sub(lambda _m: block, text)
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    note_path.write_text(text, encoding="utf-8")


def main() -> None:
    errors = check_claims()
    if errors:
        print(f"[!] {len(errors)} claim record(s) need fixing:")
        for e in errors:
            print("    " + e)
        sys.exit(1)
    claims, pages, missing = load_claims()
    if not claims:
        print("[!] No claim records in sources/claims/")
        sys.exit(1)
    OUT_DIR.mkdir(exist_ok=True)
    by_note: dict[str, list[dict]] = defaultdict(list)
    for c in claims:
        by_note[c.get("note") or "(no note)"].append(c)
    totals = Counter(c["status"] for c in claims)
    dates = sorted({c.get("fetched_on") for c in claims if c.get("fetched_on")})

    # 1. Ledger
    out = ["---", "type: reference", "system: qa", 'file: "sources/claims/*.json"', "connects_from:",
           '  - "[[index]]"', "connects_to:", '  - "[[Install Cross-Check List]]"', "---", "",
           "# Verification Ledger", "",
           f"Every claim below was checked against a primary source on {', '.join(dates) or 'unknown'}. "
           "The machine-readable records are in `sources/claims/`; this page and the block at the end of each "
           "note are generated from them by `scripts/build_sources.py`. Some records were later settled "
           "from a game install (0.40.6.0, and a few from 0.41.0.0); their source column says so.", "",
           "| Status | Meaning | Claims |", "| :--- | :--- | ---: |",
           f"| Confirmed | A primary source states it | {totals['confirmed']} |",
           f"| Partly right | Right idea, wrong detail; see correction | {totals['partly']} |",
           f"| Contradicted | The source says otherwise | {totals['contradicted']} |",
           f"| Outdated | Was true for an older game version | {totals['outdated']} |",
           f"| No source found | Could not be confirmed online; test against an install | {totals['unverified']} |",
           f"| Advice | A recommendation, not a checkable fact | {totals['advice']} |",
           f"| **Total** | | **{len(claims)}** |", ""]
    for note in sorted(by_note):
        group = sorted(by_note[note], key=lambda c: STATUS_ORDER.index(c["status"]))
        stem = Path(note).stem
        title = f"[[{stem}]]" if (ROOT / note).exists() and note.endswith(".md") and stem not in ("README", "CHANGELOG", "AGENTS") else f"`{note}`"
        out += [f"## {title}", "", "| Claim | Status | Source | What the source says / correction |",
                "| :--- | :--- | :--- | :--- |"]
        for c in group:
            detail = esc(c.get("evidence"))
            if c["status"] != "confirmed" and c.get("correction"):
                detail += f" **Correction:** {esc(c['correction'])}"
            out.append(f"| {esc(c.get('claim'))} | {STATUS_LABEL[c['status']]} | {source_cell(c)} | {detail} |")
        out.append("")
    if pages:
        out += ["## Pages consulted", "", "| Page | Last updated | Game version shown |", "| :--- | :--- | :--- |"]
        seen = set()
        for p in sorted(pages, key=lambda p: str(p.get("url"))):
            if not p.get("url") or p["url"] in seen:
                continue
            seen.add(p["url"])
            out.append(f"| [{esc(p.get('title') or p['url'])}]({p['url']}) | {esc(p.get('page_updated') or '—')} | "
                       f"{esc(p.get('game_version_shown') or '—')} |")
        out.append("")
    if missing:
        out += ["## Topics the official docs cover that the vault does not yet", ""]
        out += [f"- {esc(m)}" for m in missing]
        out.append("")
    (OUT_DIR / "Verification Ledger.md").write_text("\n".join(out), encoding="utf-8")

    # 2. Install cross-check list
    need = [c for c in claims if c.get("install_check")]
    need.sort(key=lambda c: (STATUS_ORDER.index(c["status"]), c.get("note") or ""))
    out = ["---", "type: checklist", "system: qa", 'file: "_ref/rule-check.json"', "connects_from:",
           '  - "[[Verification Ledger]]"', "connects_to:", '  - "[[Local Vehicle Data (beamgraph CLI)]]"', "---", "",
           "# Install Cross-Check List", "",
           "Claims that can be settled by reading the files of a real BeamNG.drive install. Claims that online "
           "sources contradicted or left open come first. Run "
           "`python scripts/beamgraph.py extract` then `verify-rules` for the automated subset "
           "(see [[Local Vehicle Data (beamgraph CLI)]]); the rest are manual look-ups.", "",
           "Status is the claim's current status in the [[Verification Ledger]]. The Install result column says what "
           "a check of a real install (game 0.40.6.0, some rows 0.41.0.0) found; an empty cell means the row has not "
           "been settled from an install yet.", "",
           "| # | Status | Claim | How to check in the install | Install result | Note |",
           "| ---: | :--- | :--- | :--- | :--- | :--- |"]
        # noqa
    for i, c in enumerate(need, 1):
        stem = Path(c.get("note") or "").stem
        result = c.get("install_result") or ("Settled from the install (see the ledger)" if c.get("source_type") == "install" else "")
        out.append(f"| {i} | {STATUS_LABEL[c['status']]} | {esc(c.get('claim'))} | {esc(c.get('install_check'))} | {esc(result)} | {esc(stem)} |")
    out.append("")
    (OUT_DIR / "Install Cross-Check List.md").write_text("\n".join(out), encoding="utf-8")

    # 3. Per-note blocks
    injected = 0
    for note, group in by_note.items():
        path = ROOT / note
        if path.exists() and path.suffix == ".md" and path.parent != ROOT and "agent-pack" not in path.parts:
            inject(path, note_block(group))
            inject_status(path, status_box(group))
            injected += 1
    # notes with no checked claims get an honest "not checked" box
    unchecked = 0
    claimed = {(ROOT / n).resolve() for n in by_note}
    for d in sorted(ROOT.glob("[0-9][0-9] - *")):
        if not d.name.startswith(VAULT_DIRS):
            continue
        for path in sorted(d.rglob("*.md")):
            if path.resolve() not in claimed:
                inject_status(path, status_box([]))
                unchecked += 1
    print(f"[OK] {len(claims)} claims -> ledger, {len(need)} install checks, {injected} notes annotated, "
          f"{unchecked} marked not checked. "
          + ", ".join(f"{STATUS_LABEL[s]}: {totals[s]}" for s in STATUS_ORDER))


if __name__ == "__main__":
    main()
