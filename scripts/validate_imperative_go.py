#!/usr/bin/env python3
"""Validate the editorial Imperative Go quest index and source-local dependencies.

This checks curriculum structure, not solution correctness or external URL reachability.
"""
from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "curriculum" / "01-Imperative-Go"
INDEX = BASE / "QUESTS.md"
ENTRY = re.compile(r"^\d+\. \[`([^`]+)`\]\(\./([^)#?]+/README\.md)\)", re.M)
LINK = re.compile(r"!?(?:\[[^\]]*\])\((\.\.?/[^)#?]+)(?:#[^)]*)?\)")

def main() -> int:
    errors: list[str] = []
    if not INDEX.is_file():
        print(f"ERROR: missing {INDEX}")
        return 1

    listing = ENTRY.findall(INDEX.read_text(encoding="utf-8"))
    if len(listing) != 23:
        errors.append(f"{INDEX}: expected 23 indexed projects, found {len(listing)}")
    targets = [p for _, p in listing]
    if len(set(targets)) != len(targets):
        errors.append("QUESTS.md repeats a project README path")

    actual = [
        p for p in BASE.rglob("README.md")
        if p.parent != BASE / "good-practices"
        and "audit" not in p.relative_to(BASE).parts
        and "examples" not in p.relative_to(BASE).parts
    ]
    expected = {(BASE / p).resolve() for p in targets}
    for p in actual:
        if p.resolve() not in expected:
            errors.append(f"unindexed project README: {p.relative_to(ROOT)}")
    for name, rel in listing:
        readme = BASE / rel
        if not readme.is_file():
            errors.append(f"{name}: missing {readme.relative_to(ROOT)}")
            continue
        source = readme.read_text(encoding="utf-8")
        for section in ("## Reconstruction learning guide", "### Skills, Tech Stack & Concepts", "### Learning Resources"):
            if section not in source:
                errors.append(f"{name}: missing section {section}")
        audit = readme.parent / "audit" / "README.md"
        if not audit.is_file():
            errors.append(f"{name}: missing audit {audit.relative_to(ROOT)}")

    # Validate relative Markdown links in learner guides and historical source/
    # audit READMEs, including images. External links are a separate quality gate.
    for readme in [INDEX, *BASE.rglob("*.md")]:
        if not readme.is_file():
            continue
        body = readme.read_text(encoding="utf-8")
        for match in LINK.finditer(body):
            dest = (readme.parent / match.group(1)).resolve()
            if not dest.is_relative_to(ROOT) or not dest.exists():
                errors.append(f"{readme.relative_to(ROOT)}: broken relative link {match.group(1)}")

    for banner in ("standard.txt", "shadow.txt", "thinkertoy.txt"):
        if not (BASE / "ascii-art" / banner).is_file():
            errors.append(f"missing banner asset: ascii-art/{banner}")

    print(f"Checked {len(listing)} indexed Imperative Go projects and {len(actual)} project README files.")
    if errors:
        for err in errors:
            print(f"ERROR: {err}")
    print(f"Total: {len(errors)} structural errors.")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
