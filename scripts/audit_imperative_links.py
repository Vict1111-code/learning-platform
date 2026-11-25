#!/usr/bin/env python3
"""Inventory current Imperative Go learner-facing external links.

Does not make network requests. Historical source blocks are excluded so
separate work can verify the editorial resource links without modifying source.
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "curriculum" / "01-Imperative-Go"
BOUNDARY = "\n---\n\n## Reconstruction learning guide"
MD_URL = re.compile(r"\]\((https?://[^\s)]+)\)")
BARE_URL = re.compile(r"https?://[^\s<>\[\"'\\)]+")
ENTRY = re.compile(r"^\d+\. \[`[^`]+`\]\(\./([^)]+/README\.md)\)", re.M)


def main() -> int:
    listing = ENTRY.findall((BASE / "QUESTS.md").read_text(encoding="utf-8"))
    links: dict[str, set[str]] = defaultdict(set)
    errors = []
    for relative in listing:
        path = BASE / relative
        content = path.read_text(encoding="utf-8")
        if BOUNDARY not in content:
            errors.append(f"{relative}: missing editorial separator")
            continue
        guide = content.split(BOUNDARY, 1)[1]
        for url in MD_URL.findall(guide):
            links[url].add(relative)

    print(f"Imperative Go: {len(listing)} projects; {len(links)} unique learner-facing resource links.")
    for url, sources in sorted(links.items()):
        print(f"{url} | {', '.join(sorted(sources))}")
    for error in errors:
        print("ERROR:", error)
    return 1 if errors or len(listing) != 23 else 0


if __name__ == "__main__":
    sys.exit(main())
