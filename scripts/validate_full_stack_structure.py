#!/usr/bin/env python3
"""Check Full Stack project inventory, enriched guides and local navigation.

Historical source/audit links are reported as warnings, without rewriting the
original content. New editorial and navigation links must resolve.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "03-Full-Stack-JS"
MARKER = "\n---\n\n## Reconstruction learning guide"
HEADINGS = ("Prerequisites", "Skills, Tech Stack & Concepts",
            "Suggested implementation milestones", "Independent test matrix",
            "Source and dependency caveats", "Learning Resources")
# Markdown path links only, excluding inline example code and HTTP URLs.
LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
FENCES = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")


def check_links(file: Path, body: str, target_errors: list[str]):
    for m in LINK.finditer(FENCES.sub("", body)):
        link = m.group(1).strip("<>")
        if link.startswith(("https:", "http:", "mailto:", "data:", "#", "tel:")):
            continue
        path = unquote(link.split("#", 1)[0].split("?", 1)[0])
        if path and not (file.parent / path).resolve().exists():
            target_errors.append(f"{file.relative_to(BASE)}: missing link {path}")


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    for rel in manifest["subjects"]:
        file = BASE / rel / "README.md"
        audit = BASE / rel / "audit" / "README.md"
        if not file.is_file() or not audit.is_file():
            errors.append(f"{rel}: missing README or peer audit")
            continue
        text = file.read_text(encoding="utf-8")
        parts = text.split(MARKER)
        if len(parts) > 2:
            errors.append(f"{rel}: duplicate reconstruction guides")
        if len(parts) == 2:
            for heading in HEADINGS:
                if not re.search(r"(?m)^### " + re.escape(heading) + r"\s*$", parts[1]):
                    errors.append(f"{rel}: missing {heading}")
            check_links(file, parts[1], errors)
        else:
            warnings.append(f"{rel}: awaiting subject-specific enrichment")
        check_links(file, parts[0], warnings)
        check_links(audit, audit.read_text(encoding="utf-8"), warnings)
    for name in ("INDEX.md", "QUESTS.md", "VALIDATION.md"):
        file = BASE / name
        if not file.is_file():
            errors.append(f"{name}: missing track navigation or validation")
        else:
            check_links(file, file.read_text(encoding="utf-8"), errors)
    for asset in manifest.get("assets", {}):
        if not (BASE / asset).is_file():
            errors.append(f"{asset}: missing source asset")
    print(f"Full Stack structure: {len(manifest['subjects'])} subjects; "
          f"{len(errors)} errors; {len(warnings)} warnings.")
    for issue in errors:
        print("ERROR:", issue)
    for item in warnings:
        print("WARN:", item)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
