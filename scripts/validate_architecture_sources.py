#!/usr/bin/env python3
"""Verify Architecture (Rust) canonical 01edu statements, audits, and assets."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "02-Architecture-Rust"
BOUNDARY = b"\n---\n\n## Reconstruction learning guide"


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors = []
    subjects = manifest["subjects"]
    assets = manifest["assets"]
    if len(subjects) != 8:
        errors.append(f"Expected 8 canonical Architecture subjects; found {len(subjects)}")
    for rel, expected in subjects.items():
        parent = BASE / rel
        readme = parent / "README.md"
        audit = parent / "audit" / "README.md"
        if not readme.is_file() or not audit.is_file():
            errors.append(f"{rel}: original README or audit missing")
            continue
        content = readme.read_bytes()
        historical = content.split(BOUNDARY, 1)[0]
        if blob_sha(historical) != expected["readme"]:
            errors.append(f"{rel}: original statement prefix mismatch")
        if blob_sha(audit.read_bytes()) != expected["audit"]:
            errors.append(f"{rel}: canonical audit mismatch")
    legacy_audits = manifest.get("legacy_audits", {})
    for rel, expected in legacy_audits.items():
        path = BASE / rel
        if not path.is_file():
            errors.append(f"{rel}: official legacy audit missing")
        elif blob_sha(path.read_bytes()) != expected:
            errors.append(f"{rel}: official legacy audit mismatch")
    for rel, expected in assets.items():
        path = BASE / rel
        if not path.is_file():
            errors.append(f"{rel}: original asset missing")
        elif blob_sha(path.read_bytes()) != expected:
            errors.append(f"{rel}: original asset mismatch")
    print(f"Architecture source verification: {len(subjects)} subject statements, "
          f"{len(subjects)} canonical audits, {len(legacy_audits)} legacy audits, "
          f"{len(assets)} assets; {len(errors)} errors.")
    for err in errors:
        print("ERROR:", err)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
