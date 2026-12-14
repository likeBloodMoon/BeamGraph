#!/usr/bin/env python3
"""
BeamGraph Rulebook Builder

Reads the rules in `sources/rules.json` and the claim records in `sources/claims/*.json` and writes:
  1. `agent-pack/AGENTS.md` (one line per rule, ending with its ID and evidence tag)
  2. `09 - Sources & Verification/Rule Index.md` (every rule with its claims and their statuses)

The evidence tag is computed from the claims on every run, never stored. The build fails when a rule
says more than its evidence supports, so the rulebook cannot drift from the ledger.

    python scripts/build_rules.py           rebuild both files
    python scripts/build_rules.py --check   exit 1 if either file is out of date (for CI)
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_FILE = ROOT / "sources" / "rules.json"
CLAIMS_DIR = ROOT / "sources" / "claims"
AGENTS_FILE = ROOT / "agent-pack" / "AGENTS.md"
INDEX_FILE = ROOT / "09 - Sources & Verification" / "Rule Index.md"

STRENGTHS = ("must", "should", "advice")
ID_PATTERN = re.compile(r"^BG-[A-Z]+-\d{3}$")
# Wording that only a `must` rule may use.
HARD_WORDS = re.compile(r"\b(must|never|always)\b", re.IGNORECASE)
SOURCE_KIND = {
    "official-docs": "docs", "patch-notes": "docs", "staff-forum": "docs", "official-github": "docs",
    "install": "install", "community": "community",
}
REFUTED = ("contradicted", "outdated")
STATUS_ORDER = ["confirmed", "partly", "contradicted", "outdated", "unverified", "advice"]
LEGEND = [
    ("docs", "confirmed by official docs, patch notes or BeamNG staff"),
    ("install", "confirmed by reading the files of a real install"),
    ("docs+install", "both"),
    ("community", "community reports only"),
    ("heuristic", "no confirmed source; treat it as advice and check the user's install"),
    ("policy", "how to work with BeamGraph, not a claim about the game"),
]


def load_claims() -> dict[str, dict]:
    claims = {}
    for f in sorted(CLAIMS_DIR.glob("*.json")):
        for c in json.loads(f.read_text(encoding="utf-8")).get("claims", []):
            claims[c["id"]] = c
    return claims


def load_rules() -> dict:
    return json.loads(RULES_FILE.read_text(encoding="utf-8"))


def evidence(rule: dict, claims: dict[str, dict]) -> str:
    """Evidence tag of a rule. A claim counts when it is confirmed; a correction counts when the source
    corrected the vault's old wording (partly, contradicted, outdated) and the rule states the corrected form."""
    if rule.get("policy"):
        return "policy"
    kinds = set()
    for cid in rule.get("claims", []):
        c = claims.get(cid, {})
        if c.get("status") == "confirmed":
            kinds.add(SOURCE_KIND.get(c.get("source_type")))
    for cid in rule.get("corrections", []):
        c = claims.get(cid, {})
        if c.get("status") in ("confirmed", "partly") + REFUTED:
            kinds.add(SOURCE_KIND.get(c.get("source_type")))
    if "docs" in kinds and "install" in kinds:
        return "docs+install"
    for kind in ("docs", "install", "community"):
        if kind in kinds:
            return kind
    return "heuristic"


def has_confirmed_claim(rule: dict, claims: dict[str, dict]) -> bool:
    return any(claims.get(cid, {}).get("status") == "confirmed"
               and SOURCE_KIND.get(claims[cid].get("source_type")) in ("docs", "install")
               for cid in rule.get("claims", []))


def validate(doc: dict, claims: dict[str, dict]) -> list[str]:
    errors = []
    sections = {s["id"] for s in doc["sections"]}
    retired = set(doc.get("retired_ids", []))
    seen = set()
    for rule in doc["rules"]:
        rid = rule.get("id", "?")
        refs = rule.get("claims", []) + rule.get("corrections", [])
        if not ID_PATTERN.match(rid):
            errors.append(f"{rid}: id must look like BG-JBEAM-003")
        if rid in seen:
            errors.append(f"{rid}: duplicate id")
        if rid in retired:
            errors.append(f"{rid}: id is retired and may not be reused")
        seen.add(rid)
        if rule.get("section") not in sections:
            errors.append(f"{rid}: unknown section {rule.get('section')!r}")
        if rule.get("strength") not in STRENGTHS:
            errors.append(f"{rid}: strength must be one of {', '.join(STRENGTHS)}")
        if not rule.get("text") or "\n" in rule["text"]:
            errors.append(f"{rid}: text must be one non-empty line")
        if rule.get("policy") and refs:
            errors.append(f"{rid}: a policy rule lists no claims")
        for cid in refs:
            if cid not in claims:
                errors.append(f"{rid}: claim {cid} does not exist in sources/claims/")
        for cid in rule.get("claims", []):
            status = claims.get(cid, {}).get("status")
            if status in REFUTED:
                errors.append(f"{rid}: claim {cid} is {status}. Rewrite the rule to the correction and move the "
                              "claim to `corrections`, or drop the claim")
        tag = evidence(rule, claims)
        if rule.get("strength") == "must":
            if tag in ("heuristic", "community"):
                errors.append(f"{rid}: a `must` rule needs confirmed evidence but is [{tag}]. "
                              "Lower its strength and wording, or add a confirmed claim")
            elif tag != "policy" and not has_confirmed_claim(rule, claims):
                errors.append(f"{rid}: a `must` rule needs at least one confirmed docs or install claim in `claims`; "
                              "corrections alone are not enough. Lower its strength and wording")
        elif HARD_WORDS.search(rule.get("text", "")):
            word = HARD_WORDS.search(rule["text"]).group(0)
            errors.append(f"{rid}: strength is `{rule.get('strength')}` but the text says \"{word}\". "
                          "Soften the wording, or make it a `must` rule with confirmed evidence")
    return errors


def render_agents(doc: dict, claims: dict[str, dict]) -> str:
    out = [f"# {doc['title']}", "", doc["intro"], "",
           "Generated by `scripts/build_rules.py` from `sources/rules.json` and `sources/claims/`. "
           "Edit those, not this file.", "",
           "Each rule ends with its ID and the evidence behind it:"]
    out += [f"- `[{tag}]` {meaning}" for tag, meaning in LEGEND]
    out += ["", "Rules that say MUST, never or always have confirmed evidence or are BeamGraph policy. The claims and "
            "sources behind each ID are in `09 - Sources & Verification/Rule Index.md` and `Verification Ledger.md`.", ""]
    for section in doc["sections"]:
        number = "" if section.get("number") is None else f"{section['number']}. "
        out.append(f"## {number}{section['title']}")
        out += [f"- {r['text']} `{r['id']}` [{evidence(r, claims)}]"
                for r in doc["rules"] if r["section"] == section["id"]]
        out.append("")
    return "\n".join(out)


def cell(text: str) -> str:
    """Make free text safe inside a Markdown table cell and stop it creating wikilinks."""
    return str(text).replace("|", "\\|").replace("[[", "[ [").replace("]]", "] ]").strip()


def status_summary(rule: dict, claims: dict[str, dict]) -> str:
    counts = Counter(claims[cid].get("status") or "unverified" for cid in rule.get("claims", []) + rule.get("corrections", []))
    known = [s for s in STATUS_ORDER if counts[s]] + sorted(s for s in counts if s not in STATUS_ORDER)
    return ", ".join(f"{counts[s]} {s}" for s in known)


def ledger_notes(rule: dict, claims: dict[str, dict]) -> str:
    """Wikilinks to the vault notes whose ledger sections hold this rule's claims."""
    stems = []
    for cid in rule.get("claims", []) + rule.get("corrections", []):
        note = claims[cid].get("note") or ""
        path = ROOT / note
        if note.endswith(".md") and path.exists() and path.parent != ROOT and "agent-pack" not in path.parts:
            if path.stem not in stems:
                stems.append(path.stem)
    return ", ".join(f"[[{s}]]" for s in stems)


def render_index(doc: dict, claims: dict[str, dict]) -> str:
    tags = Counter(evidence(r, claims) for r in doc["rules"])
    out = ["---", "type: reference", "system: qa", 'file: "sources/rules.json"', "connects_from:",
           '  - "[[index]]"', "connects_to:", '  - "[[Verification Ledger]]"', "---", "",
           "# Rule Index", "",
           f"The {len(doc['rules'])} rules of `agent-pack/AGENTS.md`, each with a stable ID, its evidence and the "
           "claims behind it. The claims and their sources are in [[Verification Ledger]], under the notes named "
           "in the last column, and in `sources/claims/`. This page and `AGENTS.md` are generated from "
           "`sources/rules.json` by `scripts/build_rules.py`.", "",
           "| Evidence | Meaning | Rules |", "| :--- | :--- | ---: |"]
    out += [f"| {tag} | {meaning[0].upper()}{meaning[1:]} | {tags[tag]} |" for tag, meaning in LEGEND]
    out += ["", "Strength is `must` (hard rule, needs confirmed evidence), `should` (recommended) or `advice`. "
            "A claim counts as evidence when it is confirmed. A correction is a claim the source corrected; it "
            "counts when the rule states the corrected form.", ""]
    for section in doc["sections"]:
        rules = [r for r in doc["rules"] if r["section"] == section["id"]]
        if not rules:
            continue
        number = "" if section.get("number") is None else f"{section['number']}. "
        out += [f"## {number}{cell(section['title'])}", "",
                "| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |",
                "| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |"]
        for r in rules:
            refs = r.get("claims", []) + [f"{cid} (correction)" for cid in r.get("corrections", [])]
            out.append(f"| {r['id']} | {cell(r['text'])} | {r['strength']} | {evidence(r, claims)} | {len(refs)} | "
                       f"{status_summary(r, claims)} | {', '.join(refs)} | {ledger_notes(r, claims)} |")
        out.append("")
    return "\n".join(out)


def main() -> int:
    doc, claims = load_rules(), load_claims()
    errors = validate(doc, claims)
    if errors:
        print(f"[FAIL] {len(errors)} problem(s) in sources/rules.json:")
        for e in errors:
            print(f"  - {e}")
        return 2
    outputs = {AGENTS_FILE: render_agents(doc, claims), INDEX_FILE: render_index(doc, claims)}
    if "--check" in sys.argv[1:]:
        stale = [p for p, text in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        for p in stale:
            print(f"[STALE] {p.relative_to(ROOT).as_posix()} is out of date. Run: python scripts/build_rules.py")
        if not stale:
            print(f"[OK] {len(doc['rules'])} rules; AGENTS.md and Rule Index are up to date.")
        return 1 if stale else 0
    for p, text in outputs.items():
        p.write_text(text, encoding="utf-8", newline="\n")
    tags = Counter(evidence(r, claims) for r in doc["rules"])
    print(f"[OK] {len(doc['rules'])} rules -> AGENTS.md, Rule Index. "
          + ", ".join(f"{tag}: {tags[tag]}" for tag, _ in LEGEND))
    return 0


if __name__ == "__main__":
    sys.exit(main())
