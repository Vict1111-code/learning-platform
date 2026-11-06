#!/usr/bin/env python3
"""Check exact official 01edu JS exercise prefixes and learner navigation."""
import hashlib
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "curriculum/00-Piscines/piscine-js"
MANIFEST = BASE / "RECOVERED-JS-SOURCES-2026-11-06.json"
BOUNDARY = "\n\n---\n\n## Reconstruction learning guide"

def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def check():
    doc = json.loads(MANIFEST.read_text())
    issues = []
    if doc["revision"] != "cf255dd85e85da3dfd55aee4873c89b25c14b04c" or len(doc["subjects"]) != 3:
        issues.append("Unexpected source revision or subject count")
    quest = BASE / doc["quest"]
    parent_index = (BASE / "QUESTS.md").read_text()
    quest_guide = (quest / "README.md").read_text()
    for item in doc["subjects"]:
        name = item["name"]
        file = quest / name / "README.md"
        if not file.is_file():
            issues.append(name + ": missing README")
            continue
        content = file.read_text()
        if content.count(BOUNDARY) != 1:
            issues.append(name + ": missing or repeated original/editorial divider")
            continue
        if git_blob(content.split(BOUNDARY, 1)[0].encode()) != item["sha"]:
            issues.append(name + ": source bytes do not match official Git blob")
        for heading in ("## Skills, Tech Stack & Concepts", "## Learning Resources"):
            if heading not in content:
                issues.append(name + ": missing " + heading)
        if "./" + name + "/README.md" not in quest_guide:
            issues.append(name + ": missing quest navigation")
        if "./" + doc["quest"] + "/" + name + "/README.md" not in parent_index:
            issues.append(name + ": missing JS Piscine index entry")
    for label, body in (("quest", quest_guide), ("index", parent_index)):
        if body.count("js-nested-array-reverser/README.md") != 1 or body.count("js-bubble-sort-analyzer/README.md") != 1 or body.count("js-insertion-sort-analyzer/README.md") != 1:
            issues.append(label + ": duplicate or missing entries")
    return issues

if __name__ == "__main__":
    errors = check()
    for e in errors:
        print("ERROR:", e)
    print("Official recovered JS source check:", len(errors), "errors")
    sys.exit(bool(errors))
