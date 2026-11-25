#!/usr/bin/env python3
"""Verify the 2026-11-25 recovered audited projects and raids against pinned official blobs.

Checks, per project in curriculum/RECOVERED-AUDITED-PROJECTS-2026-11-25.json:
- every listed official file exists and matches its Git blob SHA;
- README.md files with an editorial guide match the official blob before the
  standard boundary, and the guide has the required headings;
- excluded official files (e.g. a live malware sample) are NOT in the repository;
- the project README is linked from its navigation file.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "curriculum" / "RECOVERED-AUDITED-PROJECTS-2026-11-25.json"
BOUNDARY = b"\n---\n\n## Reconstruction learning guide"
GUIDE_HEADINGS = ("### Prerequisites", "### Skills, Tech Stack & Concepts", "### Learning Resources")


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    errors = []
    checked = 0
    for project in manifest["projects"]:
        local = ROOT / project["local_path"]
        for rel, expected in project["files"].items():
            path = local / rel
            if not path.is_file():
                errors.append(f"missing {path.relative_to(ROOT)}")
                continue
            data = path.read_bytes()
            if rel == "README.md" and project["editorial_guide_appended"]:
                if BOUNDARY not in data:
                    errors.append(f"{path.relative_to(ROOT)}: missing editorial guide boundary")
                    continue
                original, guide = data.split(BOUNDARY, 1)
                for heading in GUIDE_HEADINGS:
                    if heading.encode() not in guide:
                        errors.append(f"{path.relative_to(ROOT)}: guide lacks '{heading}'")
                data = original
            if blob_sha(data) != expected:
                errors.append(f"{path.relative_to(ROOT)}: official blob mismatch")
            checked += 1
        nav = ROOT / project["navigation"]
        target = (local / "README.md").relative_to(nav.parent) if (local / "README.md").is_relative_to(nav.parent) else None
        nav_text = nav.read_text(encoding="utf-8") if nav.is_file() else ""
        link = f"./{target.as_posix()}" if target else None
        folder = f"`{local.name}`"
        if not ((link and link in nav_text) or folder in nav_text):
            errors.append(f"{project['local_path']}: not linked from {project['navigation']}")
    for official in manifest["excluded_official_files"]:
        name = pathlib.PurePosixPath(official).name
        if list((ROOT / "curriculum").rglob(name)):
            errors.append(f"excluded file present in repository: {name}")
    for rel, expected in manifest["shared_resources"].items():
        path = ROOT / rel
        if not path.is_file() or blob_sha(path.read_bytes()) != expected:
            errors.append(f"shared resource mismatch: {rel}")
    for e in errors:
        print("ERROR:", e)
    print(f"Recovered projects: {len(manifest['projects'])} projects, {checked} official files verified, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
