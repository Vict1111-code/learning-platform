#!/usr/bin/env python3
"""Offline integrity gate for Video Games' LOCAL snapshot (not upstream certification)."""
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "curriculum" / "10-Video-Games"
MANIFEST = TRACK / "LOCAL-SNAPSHOT-MANIFEST.json"
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
# Editorial guides are appended after this boundary; the pinned statement SHA
# verifies the ORIGINAL statement bytes before it (the audit is pinned whole).
GUIDE_BOUNDARY = b"\n---\n\n## Reconstruction learning guide"
LINK_RE = re.compile(r'''!?\[[^\]]*\]\(([^)]+)\)|(?:src|href)=['"]([^'"]+)['"]''')


def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def validate(base=TRACK, manifest_path=MANIFEST):
    problems = []
    warnings = []
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    projects = data["projects"]
    if len(projects) != 10:
        problems.append(f"Expected 10 local projects, got {len(projects)}")
    if data.get("source_status") != "local_snapshot_only_not_upstream_authenticated":
        problems.append("Manifest must not certify official upstream equivalence")
    index = (base / "INDEX.md").read_text(encoding="utf-8")
    quests = (base / "QUESTS.md").read_text(encoding="utf-8")
    galaxy_visual_order = [
        "firing-range", "widget-factory", "army-of-one", "vehicle-physics",
        "zombie-ai", "nascar-online-alpha", "mouse-vr", "the-pages",
        "stealth-boom", "jumpo",
    ]
    positions = [quests.find(f"./{name}/README.md") for name in galaxy_visual_order]
    if any(pos < 0 for pos in positions) or positions != sorted(positions):
        problems.append("QUESTS.md deviates from user-supplied Galaxy Video Games node sequence")
    for name, record in sorted(projects.items()):
        if not re.fullmatch(r"[a-z][a-z0-9-]+", name):
            problems.append(f"Invalid project folder name: {name}")
            continue
        if record.get("first_party_upstream_verified") is not False:
            problems.append(f"{name}: upstream verification must remain false absent independent evidence")
        if f"`{name}`" not in index or f"./{name}/README.md" not in quests:
            problems.append(f"{name}: missing navigation link")
        for key, relative in (
            ("statement_git_blob_sha", f"{name}/README.md"),
            ("audit_git_blob_sha", f"{name}/audit/README.md"),
        ):
            path = base / relative
            if not path.is_file():
                problems.append(f"Missing {relative}")
                continue
            expected = record.get(key, "")
            raw = path.read_bytes()
            if key == "statement_git_blob_sha" and GUIDE_BOUNDARY in raw:
                raw = raw.split(GUIDE_BOUNDARY, 1)[0]  # verify original statement prefix only
            if not SHA_RE.fullmatch(expected):
                problems.append(f"Invalid recorded SHA: {relative}")
            elif blob_sha(raw) != expected:
                problems.append(f"Changed local snapshot: {relative} (review and repin intentionally)")
        readme = base / name / "README.md"
        if not readme.is_file():
            continue
        source = readme.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(source):
            link = (match.group(1) or match.group(2)).strip().split(" ")[0].strip("<>")
            if not link or link.startswith(("#", "mailto:", "data:")):
                continue
            parsed = urlsplit(link)
            if parsed.scheme in ("http", "https"):
                continue  # Offline checks must not imply the URL is reachable.
            if parsed.scheme or link.startswith("//"):
                warnings.append(f"{name}: unhandled link scheme: {link}")
                continue
            local = unquote(parsed.path)
            if not local:
                continue
            # Source-preserved links may be legacy; report without rewriting originals.
            destination = readme.parent / local
            if not destination.exists():
                warnings.append(f"{name}: unresolved local source link {link}")
    for relative, expected in data.get("local_assets", {}).items():
        asset = base / relative
        if not asset.is_file():
            problems.append(f"Missing pinned asset: {relative}")
        elif blob_sha(asset.read_bytes()) != expected:
            problems.append(f"Changed pinned asset: {relative}")
    edges = data.get("required_dependency_edges", [])
    if ["widget-factory", "zombie-ai"] not in edges:
        problems.append("Missing source-confirmed Widget Factory -> Zombie AI dependency")
    for prerequisite, project in edges:
        if prerequisite not in projects or project not in projects:
            problems.append(f"Dependency refers to absent project: {prerequisite} -> {project}")
    return problems, warnings


def main():
    errors, warnings = validate()
    print(f"Video Games: {len(errors)} errors, {len(warnings)} source-link warnings")
    for item in errors:
        print("ERROR:", item)
    for item in warnings:
        print("WARN:", item)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
