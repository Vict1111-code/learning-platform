#!/usr/bin/env python3
"""Validate quest ordering, exercise coverage, and internal navigation links."""
from pathlib import Path
from collections import Counter
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "curriculum" / "00-Piscines"
TRACKS = ("go", "js", "rust", "ai", "flutter", "blockchain", "ui", "ux", "java", "devops", "ai-go", "legacy-beginner")
LINK = re.compile(r"\]\((\.\.?/[^)#?]+)(?:#[^)]*)?\)")
EXERCISE = re.compile(r"^\d+\. \[`([^`]+)`\]\((\./[^)]+/README\.md)\)", re.M)


KNOWN_GAPS = {(g["source"], g["target"]) for g in __import__("json").loads(
    (BASE / "KNOWN-UPSTREAM-LINK-GAPS.json").read_text(encoding="utf-8"))["gaps"]}


def main():
    issues, warnings, counted = [], [], 0
    for track in TRACKS:
        home = BASE / ("piscine-" + track)
        index = home / "QUESTS.md"
        if not index.exists():
            issues.append(f"{track}: missing QUESTS.md")
            continue
        all_names = []
        for quest in sorted(home.glob("quest-*")):
            if not quest.is_dir():
                continue
            guide = quest / "README.md"
            if not guide.exists():
                issues.append(f"{quest}: missing README.md")
                continue
            text = guide.read_text()
            exercises = EXERCISE.findall(text)
            names = [name for name, _ in exercises]
            actual = {p.name for p in quest.iterdir() if p.is_dir()}
            for name, href in exercises:
                if not (quest / href).resolve().is_file():
                    issues.append(f"{quest}: broken exercise link {href}")
            for missing in sorted(actual - set(names)):
                issues.append(f"{quest}: unlisted exercise {missing}")
            all_names.extend(names)
            counted += len(actual)
            for md in quest.glob("*/README.md"):
                body = md.read_text()
                for heading in ("Skills, Tech Stack & Concepts", "Learning Resources"):
                    if heading not in body:
                        warnings.append(f"{md}: missing {heading}")
                for href in LINK.findall(body):
                    if (str(md.relative_to(BASE.parent.parent)), href) in KNOWN_GAPS:
                        continue
                    if not (md.parent / href).resolve().exists():
                        issues.append(f"{md}: broken exercise-local link {href}")
            for md in (guide,):
                for href in LINK.findall(md.read_text()):
                    if not (md.parent / href).resolve().exists():
                        issues.append(f"{md}: broken navigation link {href}")
        index_body = index.read_text()
        indexed_names = [name for name, _ in EXERCISE.findall(index_body)]
        if indexed_names != all_names:
            issues.append(f"{track}: QUESTS.md order/coverage differs from quest guides")
        for href in LINK.findall(index_body):
            if not (index.parent / href).resolve().exists():
                issues.append(f"{index}: broken link {href}")
        for name, n in Counter(all_names).items():
            if n > 1:
                issues.append(f"{track}: duplicated exercise {name} ({n} occurrences)")
    print(f"Checked {counted} exercise folders across {len(TRACKS)} Piscines.")
    for item in issues:
        print("ERROR:", item)
    for item in warnings:
        print("WARN:", item)
    print(f"Total: {len(issues)} structural errors, {len(warnings)} missing-section warnings.")
    return bool(issues)


if __name__ == "__main__":
    sys.exit(main())
