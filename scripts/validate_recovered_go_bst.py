#!/usr/bin/env python3
"""Guard three newly recovered official 01edu Go BST subjects against source edits.

These hashes refer to original Git blobs in 01-edu/public, pinned at
cf255dd85e85da3dfd55aee4873c89b25c14b04c. Editorial content after
the unique divider is deliberately excluded.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUEST = ROOT / "curriculum/00-Piscines/piscine-go/quest-05-linked-lists-and-trees"
INDEX = ROOT / "curriculum/00-Piscines/piscine-go/QUESTS.md"
ORIGINAL_SHA = {
    "btreeapplypreorder": "5c9f154a68298d1bc8ecc5b501603d4123be6556",
    "btreeapplypostorder": "4c5f6121bc9987491dc681642d61c728bb8cda02",
    "btreesearchitem": "a364f57a5207d0f9eed2f5e19816539bd3e62211",
}
DIVIDER = "\n\n---\n\n## Reconstruction learning guide"


def git_blob_sha(content: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest()


def check():
    errors = []
    guide = (QUEST / "README.md").read_text(encoding="utf-8")
    index = INDEX.read_text(encoding="utf-8")
    for slug, expected in ORIGINAL_SHA.items():
        p = QUEST / slug / "README.md"
        if not p.is_file():
            errors.append(f"Missing recovered official subject: {p}")
            continue
        content = p.read_text(encoding="utf-8")
        if content.count(DIVIDER) != 1:
            errors.append(f"{slug}: missing/duplicate editorial boundary")
            continue
        original = content.split(DIVIDER, 1)[0].encode("utf-8")
        if git_blob_sha(original) != expected:
            errors.append(f"{slug}: official original README bytes changed")
        for heading in ("## Skills, Tech Stack & Concepts", "## Learning Resources"):
            if heading not in content:
                errors.append(f"{slug}: missing learner guide heading {heading}")
        if f"./{slug}/README.md" not in guide:
            errors.append(f"{slug}: missing Quest 05 navigation")
        if f"./quest-05-linked-lists-and-trees/{slug}/README.md" not in index:
            errors.append(f"{slug}: missing main Go index link")
    for doc, text in [("Quest 05", guide), ("Go QUESTS.md", index)]:
        slugs = [m.group(1) for m in re.finditer(
            r"^\d+\. \[\`(btree[a-z]+)\`\]\(", text, flags=re.MULTILINE
        )]
        required = ["btreeinsertdata", "btreeapplypreorder",
                    "btreeapplypostorder", "btreeapplyinorder",
                    "btreeisbinary", "btreesearchitem",
                    "btreetransplant", "btreedeletenode"]
        try:
            positions = [slugs.index(s) for s in required]
            if positions != sorted(positions):
                errors.append(f"{doc}: recovered BST progression out of order")
        except ValueError as e:
            errors.append(f"{doc}: missing a required BST task: {e}")
    return errors


if __name__ == "__main__":
    problems = check()
    for problem in problems:
        print("ERROR:", problem)
    print(f"Recovered Go BST source preservation: {len(ORIGINAL_SHA)} originals, {len(problems)} errors")
    sys.exit(1 if problems else 0)
