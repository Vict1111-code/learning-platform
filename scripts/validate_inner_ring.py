#!/usr/bin/env python3
"""Preserve 01edu Inner Ring original statements, audits and Tetris fixtures.

Original material is compared to pinned Git blob SHAs; historical broken links
are warnings, while broken editorial or track navigation links are errors.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "06-Inner-Ring-Imperative-Algorithm"
SUBJECTS = {"tetris-optimizer", "atm-management-system", "push-swap", "my-ls-1", "net-cat"}
FIXTURES = {
    f"tetris-optimizer/{name}/README.md" for name in (
        "badexample00", "badexample01", "badexample02", "badexample03",
        "badexample04", "badformat", "goodexample00", "goodexample01",
        "goodexample02", "goodexample03", "hardexam")
}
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


def check_links(file: Path, text: str, findings: list[str]) -> None:
    for match in LINK.finditer(FENCES.sub("", text)):
        link = match.group(1).strip("<>").split("#", 1)[0].split("?", 1)[0]
        if not link or link.startswith(("https:", "http:", "mailto:", "data:", "tel:")):
            continue
        if not (file.parent / link).resolve().exists():
            findings.append(f"{file.relative_to(BASE)}: broken relative link {link}")


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    if set(manifest.get("subjects", {})) != SUBJECTS:
        errors.append("Inner Ring subject roster differs from five original projects")
    if set(manifest.get("fixtures", {})) != FIXTURES:
        errors.append("Inner Ring Tetris fixture roster differs from eleven original examples")
    for subject in sorted(SUBJECTS):
        file = BASE / subject / "README.md"
        audit = BASE / subject / "audit" / "README.md"
        if not file.is_file() or not audit.is_file():
            errors.append(f"{subject}: original README or canonical audit missing")
            continue
        parts = file.read_bytes().split(BOUNDARY)
        expected = manifest.get("subjects", {}).get(subject, {})
        if len(parts) != 2:
            errors.append(f"{subject}: expected exactly one reconstruction guide")
        if blob_sha(parts[0]) != expected.get("readme"):
            errors.append(f"{subject}: original statement Git blob SHA mismatch")
        if blob_sha(audit.read_bytes()) != expected.get("audit"):
            errors.append(f"{subject}: original audit Git blob SHA mismatch")
        check_links(file, parts[0].decode("utf-8"), warnings)
        check_links(audit, audit.read_text(encoding="utf-8"), warnings)
        if len(parts) == 2:
            guide = parts[1].decode("utf-8")
            for heading in HEADINGS:
                if not re.search(r"(?m)^### " + re.escape(heading) + r"\s*$", guide):
                    errors.append(f"{subject}: missing guide section {heading}")
            check_links(file, guide, errors)
    for fixture in sorted(FIXTURES):
        file = BASE / fixture
        if not file.is_file() or blob_sha(file.read_bytes()) != manifest.get("fixtures", {}).get(fixture):
            errors.append(f"{fixture}: original Tetris fixture missing or changed")
    for document in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "AUDIT-MATRIX.md", "GALAXY-PLACEMENT-REVIEW.md", "VALIDATION.md"):
        file = BASE / document
        if not file.is_file():
            errors.append(f"{document}: missing track documentation")
        else:
            check_links(file, file.read_text(encoding="utf-8"), errors)
    print(f"Inner Ring source gate: {len(SUBJECTS)} projects, "
          f"{len(SUBJECTS)} audits, {len(FIXTURES)} fixtures; "
          f"{len(errors)} errors, {len(warnings)} historical-link warnings")
    for issue in errors:
        print("ERROR:", issue)
    for issue in warnings:
        print("WARN:", issue)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
