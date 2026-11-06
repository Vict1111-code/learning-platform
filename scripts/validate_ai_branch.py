#!/usr/bin/env python3
"""Protect the FIVE pre-existing local AI statement/audit versions and learning guides.

These local sources are *not* asserted to be byte-equal to the latest official
01-edu/Branch-AI originals. SOURCE-MANIFEST tracks both identities separately.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "09-Artificial-Intelligence"
SUBJECTS = {"credit-scoring", "emotions-detector", "kaggle-titanic", "nlp-scraper", "sp500-strategies"}
BOUNDARY = b"\n---\n\n## Reconstruction learning guide"
HEADINGS = (
    "Prerequisites", "Skills, Tech Stack & Concepts",
    "Suggested implementation milestones", "Independent test matrix",
    "Source and dependency caveats", "Learning Resources",
)
LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
FENCE = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")
DOCS = ("INDEX.md", "PROVENANCE.md", "QUESTS.md", "PREREQUISITES.md", "VALIDATION.md")


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def local_links(file: Path, body: str, findings: list[str]) -> None:
    for match in LINK.finditer(FENCE.sub("", body)):
        raw = match.group(1).strip("<>")
        href = raw.split("#", 1)[0].split("?", 1)[0]
        if not href or href.startswith(("https:", "http:", "mailto:", "data:", "tel:")):
            continue
        if not (file.parent / href).resolve().exists():
            findings.append(f"{file.relative_to(BASE)}: broken relative link {href}")


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    if set(manifest.get("subjects", {})) != SUBJECTS:
        errors.append("AI source roster must match five verified local parents")
    for name in sorted(SUBJECTS):
        statement = BASE / name / "README.md"
        audit = BASE / name / "audit" / "README.md"
        archived = BASE / name / "_from-Branch-AI-repo" / "README.md"
        if not statement.is_file() or not audit.is_file() or not archived.is_file():
            errors.append(f"{name}: missing statement, audit or preserved Branch-AI reference")
            continue
        content = statement.read_bytes()
        parts = content.split(BOUNDARY)
        expected = manifest.get("subjects", {}).get(name, {})
        if len(parts) != 2:
            errors.append(f"{name}: expected exactly one learning-guide boundary")
        if blob_sha(parts[0]) != expected.get("local_original_readme"):
            errors.append(f"{name}: pre-enrichment local statement Git blob mismatch")
        if blob_sha(audit.read_bytes()) != expected.get("local_original_audit"):
            errors.append(f"{name}: existing local peer-audit Git blob mismatch")
        if blob_sha(archived.read_bytes()) != expected.get("preserved_branch_ai_copy_readme"):
            errors.append(f"{name}: preserved upstream-reference copy modified")
        if expected.get("upstream_exact_match") is not False:
            errors.append(f"{name}: provenance must not falsely certify current official equivalence")
        if not expected.get("official_upstream_readme") or not expected.get("official_upstream_audit"):
            errors.append(f"{name}: missing independent upstream hash documentation")
        if len(parts) == 2:
            guide = parts[1].decode("utf-8")
            for heading in HEADINGS:
                if not re.search(r"(?m)^### " + re.escape(heading) + r"\s*$", guide):
                    errors.append(f"{name}: missing guide section {heading}")
            local_links(statement, guide, errors)
        local_links(statement, parts[0].decode("utf-8"), warnings)
        local_links(audit, audit.read_text(encoding="utf-8"), warnings)
    for doc in DOCS:
        file = BASE / doc
        if not file.is_file():
            errors.append(f"{doc}: missing track documentation")
        else:
            local_links(file, file.read_text(encoding="utf-8"), errors)
    print(f"AI track gate: {len(SUBJECTS)} adapted local statements, audits and archived source copies; "
          f"{len(errors)} errors, {len(warnings)} historical link warnings")
    for item in errors:
        print("ERROR:", item)
    for item in warnings:
        print("WARN:", item)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
