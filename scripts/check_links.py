#!/usr/bin/env python3
"""Check every external link in the repository.

Collects the http(s) links from tracked text files (notes, claim records, scripts, starters, workflows),
skips generated pages and the single-file bundle, and requests each one once. A link counts as working
when the server answers with a status below 400. Sites that refuse automated requests (403, 429) are
reported separately, because a person can usually still open them, and so are removed pages listed with a
reason in `sources/link-exceptions.json`. The report goes to
`_ref/link-check.json` and the console.

    python scripts/check_links.py [--list] [--only DOMAIN] [--timeout 20] [--workers 8]

Needs network access; not part of the offline test suite. MIT licence.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_ref" / "link-check.json"
EXCEPTIONS = ROOT / "sources" / "link-exceptions.json"
TEXT_SUFFIXES = {".md", ".json", ".py", ".lua", ".vue", ".yml", ".yaml", ".ts", ".jbeam", ".pc", ".txt", ".scss"}
SKIP = ("dist/", "09 - Sources & Verification/Verification Ledger.md", "09 - Sources & Verification/Install Cross-Check List.md")
URL = re.compile(r"https?://[^\s<>\"'`)\]|]+")
# placeholders and examples that are not meant to resolve
IGNORE = re.compile(r"example\.(org|com)|localhost|127\.0\.0\.1|<|\{|%s|\$\{")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; BeamGraph-linkcheck)", "Accept": "text/html,*/*;q=0.8"}


def tracked_files() -> list[Path]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [ROOT / f for f in out.splitlines() if Path(f).suffix.lower() in TEXT_SUFFIXES and not f.startswith(SKIP)]


def collect() -> dict[str, list[str]]:
    where: dict[str, list[str]] = defaultdict(list)
    for f in tracked_files():
        try:
            text = f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for m in URL.finditer(text):
            url = m.group(0).rstrip(".,;:*_")
            if url.endswith("/)"):
                url = url[:-1]
            if IGNORE.search(url):
                continue
            rel = f.relative_to(ROOT).as_posix()
            if rel not in where[url]:
                where[url].append(rel)
    return dict(sorted(where.items()))


def check(url: str, timeout: int) -> dict:
    target = url.split("#", 1)[0]
    last = {}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(target, method=method, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return {"status": r.status, "final_url": r.geturl() if r.geturl() != target else None}
        except urllib.error.HTTPError as e:
            last = {"status": e.code}
            if method == "HEAD" and e.code in (400, 403, 404, 405, 429, 500, 501):
                continue  # many servers answer HEAD badly; try GET
            return last
        except Exception as e:  # noqa: BLE001 - network errors of any kind
            last = {"status": None, "error": f"{type(e).__name__}: {e}"[:200]}
    return last


def classify(res: dict) -> str:
    st = res.get("status")
    if st is not None and st < 400:
        return "ok"
    if st in (401, 403, 429, 999):
        return "refused"
    return "broken"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--list", action="store_true", help="only list the links and where they are")
    ap.add_argument("--only", help="check only links whose host contains this text")
    ap.add_argument("--timeout", type=int, default=20)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args(argv)
    links = collect()
    if a.only:
        links = {u: w for u, w in links.items() if a.only in u.split("/")[2]}
    if a.list:
        for u, w in links.items():
            print(f"{u}  <- {', '.join(w[:3])}{' ...' if len(w) > 3 else ''}")
        print(f"{len(links)} links")
        return 0
    known = {u: why for u, why in json.loads(EXCEPTIONS.read_text(encoding="utf-8")).items()
             if not u.startswith("_")} if EXCEPTIONS.exists() else {}
    links_known = {u: links.pop(u) for u in list(links) if u in known}
    started = time.time()
    results = {}
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(check, u, a.timeout): u for u in links}
        for fut in cf.as_completed(futs):
            results[futs[fut]] = fut.result()
    report = {"checked_on": time.strftime("%Y-%m-%d"), "seconds": round(time.time() - started, 1), "links": []}
    counts = defaultdict(int)
    for u in links:
        r = results[u]
        kind = classify(r)
        counts[kind] += 1
        report["links"].append({"url": u, "result": kind, **r, "files": links[u]})
    report["totals"] = dict(counts)
    report["known_removed"] = known
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(report, indent=1), encoding="utf-8")
    for row in report["links"]:
        if row["result"] != "ok":
            print(f"[{row['result'].upper()}] {row.get('status') or row.get('error')}  {row['url']}  <- {row['files'][0]}")
    for u, why in known.items():
        if u in links_known:
            print(f"[REMOVED, LISTED] {u}: {why}")
    print(f"{len(links) + len(links_known)} links: " + ", ".join(f"{v} {k}" for k, v in sorted(counts.items())) + f", {len(links_known)} listed as removed -> {OUT}")
    return 1 if counts["broken"] else 0


if __name__ == "__main__":
    sys.exit(main())
