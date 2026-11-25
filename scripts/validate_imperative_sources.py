#!/usr/bin/env python3
"""Offline verification of original 01edu Imperative-Go source provenance.

Checks exact original Git blob identities of historical README prefixes, peer
audits and selected original assets. No network or student solutions required.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "curriculum" / "01-Imperative-Go"
MANIFEST = BASE / "SOURCE-MANIFEST.json"
DELIMITER = b"\n---\n\n## Reconstruction learning guide"


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def main() -> int:
    errors: list[str] = []
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    subjects: dict[str, dict[str, str]] = manifest["subjects"]
    assets: dict[str, str] = manifest["assets"]

    if len(subjects) != 23:
        errors.append(f"Manifest expected 23 official project subjects, found {len(subjects)}")

    for relative, source in subjects.items():
        readme = BASE / relative / "README.md"
        audit = BASE / relative / "audit" / "README.md"
        if not readme.is_file():
            errors.append(f"Missing subject README: {relative}")
        else:
            content = readme.read_bytes()
            if DELIMITER not in content:
                errors.append(f"{relative}: missing editorial guide boundary")
            else:
                historical, _ = content.split(DELIMITER, 1)
                actual = git_blob_sha(historical)
                if actual != source["readme"]:
                    errors.append(f"{relative}: historical original mismatch (got {actual}; expected {source['readme']})")
        if not audit.is_file():
            errors.append(f"Missing canonical original peer audit: {relative}")
        else:
            actual = git_blob_sha(audit.read_bytes())
            if actual != source["audit"]:
                errors.append(f"{relative}: original audit mismatch (got {actual}; expected {source['audit']})")

    for relative, expected in assets.items():
        path = BASE / relative
        if not path.is_file():
            errors.append(f"Missing source asset: {relative}")
        else:
            payload = path.read_bytes()
            if relative == "good-practices/README.md":
                provenance_marker = b"\n---\n\n## Reconstruction provenance"
                if provenance_marker not in payload:
                    errors.append("good-practices/README.md: missing editorial provenance boundary")
                    continue
                payload = payload.split(provenance_marker, 1)[0]
            actual = git_blob_sha(payload)
            if actual != expected:
                errors.append(f"{relative}: original asset mismatch (got {actual}; expected {expected})")

    print(f"Verified {len(subjects)} original subject README prefixes, "
          f"{len(subjects)} canonical audits, {len(assets)} assets.")
    print(f"Source: {manifest['source_repository']}@{manifest['source_ref']}, "
          f"tree {manifest['source_tree_sha']}")
    for error in errors:
        print("ERROR:", error)
    print(f"Total: {len(errors)} provenance errors.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
