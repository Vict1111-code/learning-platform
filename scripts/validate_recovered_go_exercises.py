#!/usr/bin/env python3
"""Verify recovered Go exercise original-source Git blobs and quest navigation."""
import hashlib
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "curriculum/00-Piscines/piscine-go"
MANIFEST = BASE / "RECOVERED-EXERCISES-2026-11-06.json"
DIVIDER = "\n\n---\n\n## Reconstruction learning guide"
TICK = chr(96)
ENTRY = re.compile(r"^\d+\. \[" + TICK + r"([^" + TICK + r"]+)" + TICK + r"\]\((\./[^)]+/README\.md)\)", re.M)

def git_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def validate():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    errors = []
    if len(manifest.get("recovered", [])) != 10:
        errors.append("Manifest must list exactly ten recovered subjects")
    if manifest.get("source_commit") != "cf255dd85e85da3dfd55aee4873c89b25c14b04c":
        errors.append("Unexpected official source revision")
    by_quest = {}
    for subject in manifest.get("recovered", []):
        name = subject["slug"]
        quest = subject["quest"]
        by_quest.setdefault(quest, []).append(name)
        root = BASE / quest / name
        path = root / "README.md"
        if not path.is_file():
            errors.append(f"{name}: missing README")
            continue
        body = path.read_text(encoding="utf-8")
        if body.count(DIVIDER) != 1:
            errors.append(f"{name}: missing or repeated editorial boundary")
            continue
        original, _ = body.split(DIVIDER, 1)
        if git_sha(original.encode("utf-8")) != subject["official_statement_sha"]:
            errors.append(f"{name}: altered official statement prefix")
        for title in ("## Skills, Tech Stack & Concepts", "## Learning Resources"):
            if title not in body:
                errors.append(f"{name}: missing {title}")
        expected = subject.get("official_main_go_sha")
        runner = root / "main.go"
        if expected is None:
            if runner.exists():
                errors.append(f"{name}: unexpected runner main.go")
        elif not runner.is_file() or git_sha(runner.read_bytes()) != expected:
            errors.append(f"{name}: original main.go missing or changed")
        if subject.get("original_public_audit_dir_present") is not False:
            errors.append(f"{name}: public audit status unverified")
    index_entries = dict(ENTRY.findall((BASE / "QUESTS.md").read_text(encoding="utf-8")))
    for quest, names in by_quest.items():
        guide = (BASE / quest / "README.md").read_text(encoding="utf-8")
        quest_entries = dict(ENTRY.findall(guide))
        for name in names:
            if quest_entries.get(name) != f"./{name}/README.md":
                errors.append(f"{name}: missing quest guide entry")
            if index_entries.get(name) != f"./{quest}/{name}/README.md":
                errors.append(f"{name}: missing index entry")
    return errors

if __name__ == "__main__":
    issues = validate()
    for issue in issues:
        print("ERROR:", issue)
    print(f"Ten recovered Go exercises and seven official examples: {len(issues)} errors")
    sys.exit(bool(issues))
