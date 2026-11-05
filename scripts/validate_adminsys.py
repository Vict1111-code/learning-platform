#!/usr/bin/env python3
"""Verify pinned 01edu AdminSys statements, audits, images and learner guides.

Original instructions and audits are immutable; relocated historical links warn.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "05-AdminSys"
SUBJECTS = {"linux", "login", "add-vm", "connect", "remote", "scan"}
BOUNDARY = b"\n---\n\n## Reconstruction learning guide"
HEADINGS = (
    "Prerequisites", "Skills, Tech Stack & Concepts",
    "Suggested implementation milestones", "Independent test matrix",
    "Source and dependency caveats", "Learning Resources",
)
LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
FENCES = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def check_links(file: Path, text: str, issues: list[str]) -> None:
    for match in LINK.finditer(FENCES.sub("", text)):
        link = match.group(1).strip("<>").split("#", 1)[0].split("?", 1)[0]
        if not link or link.startswith(("https:", "http:", "mailto:", "data:", "tel:")):
            continue
        if not (file.parent / link).resolve().exists():
            issues.append(f"{file.relative_to(BASE)}: broken relative link {link}")


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    if set(manifest.get("subjects", {})) != SUBJECTS:
        errors.append("AdminSys subject roster differs from six verified projects")
    for name in sorted(SUBJECTS):
        file = BASE / name / "README.md"
        audit = BASE / name / "audit" / "README.md"
        if not file.is_file() or not audit.is_file():
            errors.append(f"{name}: missing original statement or audit")
            continue
        parts = file.read_bytes().split(BOUNDARY)
        expected = manifest.get("subjects", {}).get(name, {})
        if len(parts) != 2:
            errors.append(f"{name}: expected exactly one reconstruction guide")
        if blob_sha(parts[0]) != expected.get("readme"):
            errors.append(f"{name}: original instruction Git blob SHA mismatch")
        if blob_sha(audit.read_bytes()) != expected.get("audit"):
            errors.append(f"{name}: original peer audit Git blob SHA mismatch")
        if len(parts) == 2:
            guide = parts[1].decode("utf-8")
            for heading in HEADINGS:
                if not re.search(r"(?m)^### " + re.escape(heading) + r"\s*$", guide):
                    errors.append(f"{name}: missing guide section {heading}")
            check_links(file, guide, errors)
        check_links(file, parts[0].decode("utf-8"), warnings)
        check_links(audit, audit.read_text(encoding="utf-8"), warnings)
    for asset, sha in manifest.get("assets", {}).items():
        file = BASE / asset
        if not file.is_file() or blob_sha(file.read_bytes()) != sha:
            errors.append(f"{asset}: missing or modified original asset")
    if len(manifest.get("assets", {})) != 4:
        errors.append("Expected four pinned original image assets")
    for name in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "VALIDATION.md"):
        file = BASE / name
        if not file.is_file():
            errors.append(f"Missing track document {name}")
        else:
            check_links(file, file.read_text(encoding="utf-8"), errors)
    print(f"AdminSys gate: {len(SUBJECTS)} sources, {len(SUBJECTS)} audits, "
          f"{len(manifest.get('assets', {}))} images; "
          f"{len(errors)} errors, {len(warnings)} original-link warnings.")
    for item in errors:
        print("ERROR:", item)
    for item in warnings:
        print("WARN:", item)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
