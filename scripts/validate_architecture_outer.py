#!/usr/bin/env python3
"""Validate four exact 01edu Architecture Outer Branch projects and original assets."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "07-Architecture-Outer-Branch"
SUBJECTS = {"corewar", "system-monitor", "wget", "zappy"}
ASSETS = {
    "corewar/data/config.md", "corewar/data/playground.zip",
    "system-monitor/mem.gif", "system-monitor/network.gif",
    "system-monitor/system.gif", "zappy/sound.png",
}
DOCS = ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "VALIDATION.md",
        "AUDIT-TRACEABILITY.md", "GALAXY-EVIDENCE.md", "ASSESSOR-CLARIFICATIONS.md")
BOUNDARY = b"\n---\n\n## Reconstruction learning guide"
HEADINGS = (
    "Prerequisites", "Skills, Tech Stack & Concepts",
    "Suggested implementation milestones", "Independent test matrix",
    "Source and dependency caveats", "Learning Resources",
)
LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
FENCE = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def local_links(file: Path, contents: str, issues: list[str]) -> None:
    for match in LINK.finditer(FENCE.sub("", contents)):
        raw = match.group(1).strip("<>")
        dest = raw.split("#", 1)[0].split("?", 1)[0]
        if not dest or dest.startswith(("http:", "https:", "mailto:", "data:", "tel:")):
            continue
        if not (file.parent / dest).resolve().exists():
            issues.append(f"{file.relative_to(BASE)}: broken relative link {dest}")


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    if set(manifest.get("subjects", {})) != SUBJECTS:
        errors.append("subject roster differs from four verified original projects")
    if set(manifest.get("assets", {})) != ASSETS:
        errors.append("original asset roster differs from six verified files")
    for name in sorted(SUBJECTS):
        statement = BASE / name / "README.md"
        audit = BASE / name / "audit" / "README.md"
        if not statement.is_file() or not audit.is_file():
            errors.append(f"{name}: missing original statement or audit")
            continue
        parts = statement.read_bytes().split(BOUNDARY)
        expected = manifest.get("subjects", {}).get(name, {})
        if len(parts) != 2:
            errors.append(f"{name}: expected exactly one reconstruction guide")
        if blob_sha(parts[0]) != expected.get("readme"):
            errors.append(f"{name}: original statement Git blob SHA mismatch")
        if blob_sha(audit.read_bytes()) != expected.get("audit"):
            errors.append(f"{name}: original audit Git blob SHA mismatch")
        if len(parts) == 2:
            supplement = parts[1].decode("utf-8")
            for heading in HEADINGS:
                if not re.search(r"(?m)^### " + re.escape(heading) + r"\s*$", supplement):
                    errors.append(f"{name}: missing guide section {heading}")
            local_links(statement, supplement, errors)
        local_links(statement, parts[0].decode("utf-8"), warnings)
        local_links(audit, audit.read_text(encoding="utf-8"), warnings)
    for rel in sorted(ASSETS):
        file = BASE / rel
        if not file.is_file() or blob_sha(file.read_bytes()) != manifest.get("assets", {}).get(rel):
            errors.append(f"{rel}: original asset missing or modified")
    for doc in DOCS:
        file = BASE / doc
        if not file.is_file():
            errors.append(f"{doc}: missing required track documentation")
        else:
            local_links(file, file.read_text(encoding="utf-8"), errors)
    print(f"Architecture Outer Branch source gate: {len(SUBJECTS)} statements, "
          f"{len(SUBJECTS)} audits, {len(ASSETS)} assets; "
          f"{len(errors)} errors, {len(warnings)} historical link warnings")
    for error in errors:
        print("ERROR:", error)
    for warn in warnings:
        print("WARN:", warn)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
