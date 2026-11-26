#!/usr/bin/env python3
"""Readability gate: every guided page must be navigable back up.

A learner can land on any exercise or project page directly. Each page that carries an
editorial guide must therefore offer an up-link, so the curriculum can be "navigated and
studied independently" (release-checklist item) rather than only read top-down.

Checks:
- every guided Piscine quest exercise (has a '## Learning Resources' or '## Curated Learning Resources' guide section) has a
  '**Navigation:**' footer linking its quest README and its Piscine roadmap;
- every guided track project links its track INDEX.md;
- the learner-facing entry points exist: curriculum/README.md and 00-Piscines/README.md.
Link targets themselves are checked by scripts/validate_relative_links.py.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CUR = ROOT / "curriculum"
# Some Piscine guides title the section "Curated Learning Resources"; it is the same section.
GUIDE = re.compile(r"^#{2,3} (?:Curated )?Learning Resources", re.M)
NAV = "**Navigation:**"


def main() -> int:
    errors = []
    for entry in (CUR / "README.md", CUR / "00-Piscines" / "README.md"):
        if not entry.is_file():
            errors.append(f"missing learner entry point: {entry.relative_to(ROOT)}")

    checked = 0
    for p in sorted(CUR.glob("00-Piscines/piscine-*/quest-*/*/README.md")):
        text = p.read_text(encoding="utf-8", errors="replace")
        if not GUIDE.search(text):
            continue
        checked += 1
        rel = p.relative_to(ROOT)
        if NAV not in text:
            errors.append(f"{rel}: guided exercise has no '{NAV}' footer")
            continue
        if "(../README.md)" not in text:
            errors.append(f"{rel}: navigation does not link its quest README")
        if "(../../QUESTS.md)" not in text:
            errors.append(f"{rel}: navigation does not link its Piscine roadmap")

    for track in sorted(list(CUR.glob("0[1-9]-*")) + list(CUR.glob("1[0-5]-*"))):
        for p in sorted(track.glob("*/README.md")):
            if p.parent.name.startswith("_") or p.parent.name == "audit":
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
            if not GUIDE.search(text):
                continue
            checked += 1
            if NAV not in text:
                errors.append(f"{p.relative_to(ROOT)}: guided project has no '{NAV}' footer")
            elif "(../INDEX.md)" not in text:
                errors.append(f"{p.relative_to(ROOT)}: navigation does not link its track INDEX")

    for e in errors:
        print("ERROR:", e)
    print(f"Navigation: {checked} guided pages checked, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
