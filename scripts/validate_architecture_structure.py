#!/usr/bin/env python3
"""Check Architecture Rust subject structure and local Markdown links.

Original source instructions are immutable: historical broken links are reported
as warnings, while broken *editorial*, navigation, audit and asset links fail CI.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "02-Architecture-Rust"
SUBJECTS = (
    "0-shell", "0-shell/scripting", "0-shell/job-control", "localhost",
    "filler", "smart-road", "rt", "multiplayer-fps"
)
REQUIRED = ("Prerequisites", "Skills, Tech Stack & Concepts",
            "Suggested implementation milestones", "Learning Resources")
GUIDE_MARKER = "\n---\n\n## Reconstruction learning guide"
# Inline Markdown images and links; ignore external URLs and anchors.
MD_LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
FENCED = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")


def links(text: str):
    """Extract local paths from Markdown, excluding code fence examples."""
    for raw in MD_LINK.findall(FENCED.sub("", text)):
        href = raw.strip("<>")
        if href.startswith(("http:", "https:", "mailto:", "tel:", "#", "data:")):
            continue
        local = unquote(href.split("#", 1)[0].split("?", 1)[0])
        if local:
            yield local


def validate_links(file: Path, text: str, errors: list[str], warnings: list[str],
                   historic: bool = False):
    for link in links(text):
        target = (file.parent / link).resolve()
        if not target.is_relative_to(BASE.resolve()):
            # Deliberate cross-track relative links are permitted if resolved.
            if not target.exists():
                (warnings if historic else errors).append(f"{file}: missing cross-track {link}")
        elif not target.exists():
            (warnings if historic else errors).append(f"{file}: missing link {link}")


def main() -> int:
    errors, warnings = [], []
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    if set(manifest["subjects"]) != set(SUBJECTS):
        errors.append("SOURCE-MANIFEST subject roster differs from Architecture roster")
    for name in SUBJECTS:
        folder = BASE / name
        readme, audit = folder / "README.md", folder / "audit" / "README.md"
        if not readme.is_file() or not audit.is_file():
            errors.append(f"{name}: missing README or original audit")
            continue
        body = readme.read_text(encoding="utf-8")
        if body.count(GUIDE_MARKER) != 1:
            errors.append(f"{name}: expected one separately marked reconstruction guide")
            continue
        original, editorial = body.split(GUIDE_MARKER, 1)
        for title in REQUIRED:
            if not re.search(r"(?m)^### " + re.escape(title) + r"\s*$", editorial):
                errors.append(f"{name}: missing guide section {title}")
        validate_links(readme, original, errors, warnings, historic=True)
        validate_links(readme, editorial, errors, warnings)
        validate_links(audit, audit.read_text(encoding="utf-8"), errors, warnings, historic=True)
    for name in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "VALIDATION.md"):
        path = BASE / name
        if not path.is_file():
            errors.append(f"missing navigation/report {name}")
        else:
            validate_links(path, path.read_text(encoding="utf-8"), errors, warnings)
    for asset in manifest.get("assets", {}):
        if not (BASE / asset).is_file():
            errors.append(f"missing official asset {asset}")
    print(f"Architecture structure: {len(SUBJECTS)} subject+audit pairs; "
          f"{len(errors)} errors; {len(warnings)} historical-link warnings")
    for item in errors:
        print("ERROR:", item)
    for item in sorted(set(warnings)):
        print("WARN:", item)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
