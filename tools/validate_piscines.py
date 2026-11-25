#!/usr/bin/env python3
"""Audit progression, README enrichment and local links in reconstructed 01edu Piscines."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1] / "curriculum" / "00-Piscines"
EXERCISE = re.compile(r"^quest-\d{2}-")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
REFERENCE = re.compile(r"^\[[^\]]+\]:\s*(\S+)", re.M)


KNOWN_GAPS = {(g["source"], g["target"]) for g in json.loads(
    (ROOT / "KNOWN-UPSTREAM-LINK-GAPS.json").read_text(encoding="utf-8"))["gaps"]}
FENCE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
INLINE_CODE = re.compile(r"`[^`\n]+`")


def local_link_errors(file: Path) -> list[dict[str, str]]:
    # Text inside fenced or inline code is not a Markdown link (e.g. `[...](3*(-1))`).
    markdown = INLINE_CODE.sub("", FENCE.sub("", file.read_text(encoding="utf-8")))
    targets = [m.group(1) for m in LINK.finditer(markdown)]
    targets += REFERENCE.findall(markdown)
    problems = []
    for raw in targets:
        value = raw.strip().strip("<>").split(' "')[0].split(" '")[0]
        url = urlsplit(value)
        if not value or value.startswith("#") or url.scheme or url.netloc:
            continue
        if value.startswith(("mailto:", "data:")):
            continue
        path = unquote(url.path)
        if not path:
            continue
        dest = (file.parent / path).resolve()
        if not dest.exists():
            if (str(file.relative_to(ROOT.parent.parent)), raw) in KNOWN_GAPS:
                continue
            problems.append({"source": str(file.relative_to(ROOT.parent.parent)), "target": raw})
    return problems


def audit() -> dict:
    report = {"piscines": {}, "broken_local_links": [], "warnings": []}
    for piscine in sorted(ROOT.glob("piscine-*")):
        if not piscine.is_dir():
            continue
        quests = sorted(x for x in piscine.iterdir() if x.is_dir() and EXERCISE.match(x.name))
        exercise_dirs = [d for q in quests for d in q.iterdir() if d.is_dir()]
        exercise_readmes = [d / "README.md" for d in exercise_dirs if (d / "README.md").is_file()]
        missing = [str(d.relative_to(ROOT)) for d in exercise_dirs if not (d / "README.md").is_file()]
        enriched = sum("## Skills, Tech Stack & Concepts" in f.read_text(encoding="utf-8") and
                       ("## Curated Learning Resources" in f.read_text(encoding="utf-8") or
                        "## Learning Resources" in f.read_text(encoding="utf-8"))
                       for f in exercise_readmes)
        report["piscines"][piscine.name] = {
            "quests": len(quests),
            "exercise_folders": len(exercise_dirs),
            "exercise_readmes": len(exercise_readmes),
            "enriched_readmes": enriched,
            "missing_exercise_readmes": missing,
        }
        if not (piscine / "QUESTS.md").is_file():
            report["warnings"].append(f"Missing QUESTS.md: {piscine.name}")
        for quest in quests:
            if not (quest / "README.md").is_file():
                report["warnings"].append(f"Missing quest README: {quest.relative_to(ROOT)}")
    for file in ROOT.rglob("*.md"):
        if "_older-version-Branch-AI-repo" in file.parts:
            continue
        report["broken_local_links"].extend(local_link_errors(file))
    report["total_quests"] = sum(v["quests"] for v in report["piscines"].values())
    report["total_exercises"] = sum(v["exercise_folders"] for v in report["piscines"].values())
    report["total_enriched"] = sum(v["enriched_readmes"] for v in report["piscines"].values())
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict", action="store_true", help="Fail on broken local links or missing READMEs")
    args = parser.parse_args()
    data = audit()
    print(json.dumps(data, indent=2))
    bad = bool(data["broken_local_links"] or data["warnings"] or any(
        v["missing_exercise_readmes"] for v in data["piscines"].values()))
    raise SystemExit(1 if args.strict and bad else 0)
