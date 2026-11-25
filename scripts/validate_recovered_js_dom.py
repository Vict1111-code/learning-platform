#!/usr/bin/env python3
"""Validate source-identical recovered official DOM statements and quest navigation."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "curriculum/00-Piscines/piscine-js"
MANIFEST = ROOT / "RECOVERED-JS-DOM-SOURCES-2026-11-06.json"
BOUNDARY = "\n\n---\n\n## Reconstruction learning guide"

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def validate():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    problems = []
    if len(data["subjects"]) != 2 or data["source_revision"] != "cf255dd85e85da3dfd55aee4873c89b25c14b04c":
        problems.append("Invalid source manifest")
    quest_dir = ROOT / data["quest"]
    quest = (quest_dir / "README.md").read_text(encoding="utf-8")
    index = (ROOT / "QUESTS.md").read_text(encoding="utf-8")
    for item in data["subjects"]:
        slug = item["slug"]
        path = quest_dir / slug / "README.md"
        if not path.is_file():
            problems.append(slug + ": missing README")
            continue
        content = path.read_text(encoding="utf-8")
        if content.count(BOUNDARY) != 1:
            problems.append(slug + ": missing/duplicate original separator")
            continue
        if blob(content.split(BOUNDARY, 1)[0].encode("utf-8")) != item["sha"]:
            problems.append(slug + ": modified official source")
        for heading in ("## Skills, Tech Stack & Concepts", "## Learning Resources"):
            if heading not in content:
                problems.append(slug + ": missing " + heading)
        if quest.count("./" + slug + "/README.md") != 1:
            problems.append(slug + ": missing/duplicated quest link")
        if index.count("./" + data["quest"] + "/" + slug + "/README.md") != 1:
            problems.append(slug + ": missing/duplicated parent index link")
    return problems

if __name__ == "__main__":
    errors = validate()
    for error in errors:
        print("ERROR:", error)
    print("Recovered official DOM subjects: 2; errors:", len(errors))
    sys.exit(bool(errors))
