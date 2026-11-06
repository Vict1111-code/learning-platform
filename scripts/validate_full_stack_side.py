#!/usr/bin/env python3
"""Protect original 01edu Full Stack Side Branch README and audit bytes and required guides."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "08-Full-Stack-Side-Branch"
SUBJECTS = {"mister-quiz", "netfix", "shop", "stock-exchange-sim"}
BOUNDARY = b"\n---\n\n## Reconstruction learning guide"
HEADINGS = ("Prerequisites", "Skills, Tech Stack & Concepts",
            "Suggested implementation milestones", "Independent test matrix",
            "Source and dependency caveats", "Learning Resources")
LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
FENCES = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def check_links(file: Path, source: str, issues: list[str]) -> None:
    for match in LINK.finditer(FENCES.sub("", source)):
        link = match.group(1).strip("<>").split("#")[0].split("?")[0]
        if not link or link.startswith(("http:", "https:", "mailto:", "data:", "#")):
            continue
        if not (file.parent / link).resolve().exists():
            issues.append(f"{file.relative_to(BASE)}: missing relative link {link}")


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    if set(manifest["subjects"]) != SUBJECTS:
        errors.append("Official Full Stack Side Branch subject roster mismatch")
    for name in sorted(SUBJECTS):
        readme = BASE / name / "README.md"
        audit = BASE / name / "audit" / "README.md"
        if not readme.is_file() or not audit.is_file():
            errors.append(f"{name}: missing README or canonical audit")
            continue
        data = readme.read_bytes()
        parts = data.split(BOUNDARY)
        if len(parts) != 2:
            errors.append(f"{name}: expected exactly one reconstruction guide")
        expected = manifest["subjects"].get(name, {})
        if blob_sha(parts[0]) != expected.get("readme"):
            errors.append(f"{name}: original instruction blob SHA mismatch")
        if blob_sha(audit.read_bytes()) != expected.get("audit"):
            errors.append(f"{name}: original audit blob SHA mismatch")
        if len(parts) == 2:
            editorial = parts[1].decode("utf-8")
            for heading in HEADINGS:
                if not re.search(r"(?m)^### " + re.escape(heading) + r"\s*$", editorial):
                    errors.append(f"{name}: missing guide section {heading}")
            check_links(readme, editorial, errors)
        check_links(readme, parts[0].decode("utf-8"), warnings)
        check_links(audit, audit.read_text(encoding="utf-8"), warnings)
    for name in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "MISSING-EXAMPLES.md", "VALIDATION.md"):
        file = BASE / name
        if not file.is_file():
            errors.append(f"{name}: missing track documentation")
        else:
            check_links(file, file.read_text(encoding="utf-8"), errors)
    for asset, sha in manifest.get("assets", {}).items():
        p = BASE / asset
        if not p.is_file() or blob_sha(p.read_bytes()) != sha:
            errors.append(f"{asset}: missing or changed pinned asset")
    print(f"Full Stack Side Branch gate: {len(SUBJECTS)} original statements/audits/guides; "
          f"{len(errors)} errors; {len(warnings)} historical-link warnings")
    for issue in errors:
        print("ERROR:", issue)
    for issue in warnings:
        print("WARN:", issue)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
