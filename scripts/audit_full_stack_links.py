#!/usr/bin/env python3
"""Inventory and optionally check external links in Full Stack JavaScript subjects.

Usage:
  python3 scripts/audit_full_stack_links.py
  python3 scripts/audit_full_stack_links.py --check --output full-stack-links.json

Inventory is deterministic and offline. --check performs bounded HTTP requests,
reports status and redirects, but does not fail CI for third-party outages.
Historical source links are never rewritten by this tool.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "curriculum" / "03-Full-Stack-JS"
SUBJECTS = (
    "make-your-game", "make-your-game/different-maps", "make-your-game/history",
    "make-your-game/score-handling", "real-time-forum",
    "real-time-forum/typing-in-progress", "graphql", "social-network",
    "social-network/cross-platform-appimage", "mini-framework", "bomberman-dom",
)
BOUNDARY = "\n---\n\n## Reconstruction learning guide"
URL = re.compile(r"https?://[^\s<>\"']+")
FENCE = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")


def normalize_url(raw: str) -> str:
    # Markdown syntax may leave closing delimiters after the actual URL.
    url = raw.rstrip(".,;:")
    # Links immediately followed by prose separators like `)/` must not
    # accidentally include the separator in the extracted URL.
    while url.endswith(")/") and url.count(")") > url.count("("):
        url = url[:-2]
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1]
    # A Markdown link wrapper can include a following `]`.
    return url.rstrip("]`")


def inventory() -> list[dict]:
    links: dict[str, dict] = {}
    for name in SUBJECTS:
        file = BASE / name / "README.md"
        full = file.read_text(encoding="utf-8")
        sections = full.split(BOUNDARY, 1)
        for i, section in enumerate(sections):
            for match in URL.finditer(FENCE.sub("", section)):
                url = normalize_url(match.group())
                entry = links.setdefault(url, {"url": url, "source_subjects": [],
                                               "editorial_subjects": []})
                key = "source_subjects" if i == 0 else "editorial_subjects"
                if name not in entry[key]:
                    entry[key].append(name)
    return sorted(links.values(), key=lambda item: item["url"])


def verify(url: str, timeout: float) -> dict:
    # Original GraphQL subject uses a learner-specific platform placeholder.
    # It cannot be queried without a legitimate campus hostname.
    if "((DOMAIN))" in url:
        return {"status": None, "final_url": None, "method": None,
                "outcome": "platform_placeholder"}
    for method in ("HEAD", "GET"):
        request = Request(url, method=method, headers={
            "User-Agent": "01edu-curriculum-resource-audit/1.0",
            "Accept": "text/html,application/pdf,*/*;q=0.1",
        })
        try:
            with urlopen(request, timeout=timeout) as response:
                return {"status": response.status, "final_url": response.url,
                        "method": method, "outcome": "reachable"}
        except HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405, 501):
                continue
            return {"status": exc.code, "final_url": exc.url, "method": method,
                    "outcome": "http_error"}
        except (TimeoutError, URLError, OSError) as exc:
            if method == "HEAD":
                continue
            return {"status": None, "final_url": None, "method": method,
                    "outcome": "request_failed", "error": str(exc)[:180]}
    return {"status": None, "final_url": None, "outcome": "request_failed"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="perform live network checks")
    parser.add_argument("--output", type=Path, help="optional JSON result file")
    parser.add_argument("--timeout", type=float, default=8.0)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    entries = inventory()
    if args.check:
        with ThreadPoolExecutor(max_workers=max(1, min(args.workers, 12))) as pool:
            futures = {pool.submit(verify, e["url"], args.timeout): e for e in entries}
            for task in as_completed(futures):
                task_entry = futures[task]
                task_entry["http"] = task.result()
    report = {
        "track": "03-Full-Stack-JS",
        "subject_count": len(SUBJECTS),
        "unique_url_count": len(entries),
        "live_checked": args.check,
        "checked_at_utc": datetime.now(timezone.utc).isoformat() if args.check else None,
        "entries": entries,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    summary = {"subjects": len(SUBJECTS), "unique_external_links": len(entries),
               "network_check": args.check}
    if args.check:
        counts: dict[str, int] = {}
        for e in entries:
            outcome = e["http"]["outcome"]
            counts[outcome] = counts.get(outcome, 0) + 1
        summary["outcomes"] = counts
    print(json.dumps(summary, indent=2))
    if args.check:
        for e in entries:
            if e["http"]["outcome"] != "reachable":
                print(f'{e["http"]["outcome"]}: {e["url"]} — {e["http"].get("status")}')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
