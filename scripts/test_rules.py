#!/usr/bin/env python3
"""
BeamGraph rulebook tests

Checks `sources/rules.json` against `sources/claims/` and that `agent-pack/AGENTS.md` and the Rule Index
are what `scripts/build_rules.py` would write now.

    python scripts/test_rules.py
"""

from __future__ import annotations

import copy
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_rules  # noqa: E402


def test_rules_file() -> None:
    doc, claims = build_rules.load_rules(), build_rules.load_claims()
    ids = [r["id"] for r in doc["rules"]]
    assert len(ids) == len(set(ids)), "rule ids are not unique"
    assert not set(ids) & set(doc.get("retired_ids", [])), "a retired rule id is in use again"
    for r in doc["rules"]:
        for cid in r.get("claims", []) + r.get("corrections", []):
            assert cid in claims, f"{r['id']} references unknown claim {cid}"
        tag = build_rules.evidence(r, claims)
        assert not (r["strength"] == "must" and tag in ("heuristic", "community")), f"{r['id']} is a must rule but [{tag}]"
    errors = build_rules.validate(doc, claims)
    assert not errors, "rules.json problems:\n" + "\n".join(errors)
    print(f"[PASS] rules.json: {len(ids)} unique ids, all claim ids exist, no must rule without confirmed evidence")


def test_validator_catches_drift() -> None:
    """Each edit below must be reported: this is what keeps the rulebook tied to the evidence."""
    doc, claims = build_rules.load_rules(), build_rules.load_claims()
    must = next(r for r in doc["rules"] if r["strength"] == "must" and r.get("claims"))
    soft = next(r for r in doc["rules"] if r["strength"] == "advice" and not r.get("policy"))

    def problems(rule_edit: dict, claim_status: str | None = None) -> list[str]:
        d, c = copy.deepcopy(doc), copy.deepcopy(claims)
        target = next(r for r in d["rules"] if r["id"] == rule_edit["id"])
        target.update(rule_edit)
        if claim_status:
            for cid in target.get("claims", []):
                c[cid]["status"] = claim_status
        return build_rules.validate(d, c)

    assert problems({"id": must["id"], "claims": [], "corrections": []}), "must rule without claims passed"
    assert problems({"id": must["id"]}, "unverified"), "must rule with unverified claims passed"
    assert problems({"id": must["id"]}, "contradicted"), "rule citing a contradicted claim passed"
    assert problems({"id": soft["id"], "text": "You must never do this."}), "hard wording on an advice rule passed"
    assert problems({"id": soft["id"], "claims": ["no-such-claim-001"]}), "unknown claim id passed"
    assert problems({"id": soft["id"], "strength": "maybe"}), "unknown strength passed"
    d = copy.deepcopy(doc)
    d["rules"].append(copy.deepcopy(d["rules"][0]))
    assert build_rules.validate(d, claims), "duplicate rule id passed"
    print("[PASS] validator rejects unsupported must rules, hard wording, refuted or unknown claims, duplicate ids")


def test_outputs_current() -> None:
    script = Path(build_rules.__file__)
    r = subprocess.run([sys.executable, str(script), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, f"build_rules.py --check failed:\n{r.stdout}{r.stderr}"
    print("[PASS] AGENTS.md and Rule Index match sources/rules.json and sources/claims/")


def test_claude_md_imports_agents() -> None:
    """Claude Code skips imports inside code spans, so CLAUDE.md needs a bare @AGENTS.md line."""
    import re
    text = (Path(build_rules.__file__).resolve().parent.parent / "agent-pack" / "CLAUDE.md").read_text(encoding="utf-8")
    assert re.search(r"(?m)^@AGENTS\.md\s*$", text), "agent-pack/CLAUDE.md has no bare @AGENTS.md import line"
    print("[PASS] CLAUDE.md imports AGENTS.md outside a code span")


def main() -> None:
    test_rules_file()
    test_validator_catches_drift()
    test_outputs_current()
    test_claude_md_imports_agents()


if __name__ == "__main__":
    main()
