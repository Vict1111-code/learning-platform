#!/usr/bin/env python3
"""Verify source-preserved Full Stack project instructions, audits and assets.

Original content ends immediately before an optional, explicitly separated
reconstruction guide. This validator never changes source files.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "03-Full-Stack-JS"
BOUNDARY = b"\n---\n\n## Reconstruction learning guide"


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    subjects = manifest["subjects"]
    expected_subjects = {
        "make-your-game", "make-your-game/different-maps",
        "make-your-game/history", "make-your-game/score-handling",
        "real-time-forum", "real-time-forum/typing-in-progress",
        "graphql", "social-network", "social-network/cross-platform-appimage",
        "mini-framework", "bomberman-dom",
    }
    if set(subjects) != expected_subjects:
        errors.append("Manifest subject roster differs from eleven verified Full Stack subjects")
    for rel, expected in subjects.items():
        readme = BASE / rel / "README.md"
        audit = BASE / rel / "audit" / "README.md"
        if not readme.is_file() or not audit.is_file():
            errors.append(f"{rel}: missing original statement or audit")
            continue
        original = readme.read_bytes().split(BOUNDARY, 1)[0]
        if blob_sha(original) != expected["readme"]:
            errors.append(f"{rel}: statement source SHA mismatch")
        if blob_sha(audit.read_bytes()) != expected["audit"]:
            errors.append(f"{rel}: original audit SHA mismatch")
    for rel, expected in manifest.get("assets", {}).items():
        file = BASE / rel
        if not file.is_file():
            errors.append(f"{rel}: missing source asset")
        elif blob_sha(file.read_bytes()) != expected:
            errors.append(f"{rel}: source asset SHA mismatch")
    print(f"Full Stack source gate: {len(subjects)} subjects, "
          f"{len(subjects)} audits, {len(manifest.get('assets', {}))} pinned assets; "
          f"{len(errors)} errors.")
    for issue in errors:
        print("ERROR:", issue)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
