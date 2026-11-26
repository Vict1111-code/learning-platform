#!/usr/bin/env python3
"""Repository-wide completeness gate for pinned official 01-edu/public subjects (offline).

Inputs (committed):
  curriculum/OFFICIAL-FILE-MANIFEST-cf255dd8.json  every official blob: path -> [sha, size]
  curriculum/OFFICIAL-FILE-EXCEPTIONS.json         reviewed exceptions

Rules, for every official subject root (a directory with README.md outside audit/):
  1. its README is present: some local README.md whose first <size> bytes hash to the
     official blob, where the official README is long enough to be evidence (>= 32 bytes;
     shorter stubs must be listed as out of scope instead), unless the root is
     listed as out of scope or as an adapted README;
  2. every other official file of the root (audit, tests, starter assets, images) has a
     byte-identical blob somewhere under curriculum/, unless it is an excluded file
     (e.g. live malware) or a pinned alternate-official-source file;
  3. excluded files are NOT in the repository, and alternate-source files still match
     their recorded local blobs.
Files outside every subject root (e.g. upstream tooling, or samecase/REDME.md whose README
name is misspelled upstream) must also be present or recorded as infrastructure.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CUR = ROOT / "curriculum"


def blob(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def main() -> int:
    manifest = json.loads((CUR / "OFFICIAL-FILE-MANIFEST-cf255dd8.json").read_text(encoding="utf-8"))["files"]
    ex = json.loads((CUR / "OFFICIAL-FILE-EXCEPTIONS.json").read_text(encoding="utf-8"))
    # A very short official README (e.g. subjects/argsort is a single newline) is a byte prefix of
    # countless files, so prefix matching would "find" it anywhere. Such stubs carry no instructions
    # and must be classified in out_of_scope_roots instead of being matched.
    MIN_EVIDENCE_BYTES = 32
    readme_sizes = {size for p, (_, size) in manifest.items()
                    if p.endswith("README.md") and size >= MIN_EVIDENCE_BYTES}

    local_blobs, readme_prefixes = {}, set()
    for path in CUR.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue
        data = path.read_bytes()
        local_blobs.setdefault(blob(data), path)
        if path.name == "README.md":
            for size in readme_sizes:
                if size <= len(data):
                    readme_prefixes.add(blob(data[:size]))

    roots = sorted({p.rsplit("/", 1)[0] for p in manifest
                    if p.endswith("/README.md") and "/audit/" not in "/" + p})
    errors, stats = [], {"roots": len(roots), "readmes": 0, "files": 0, "excepted": 0}
    for r in roots:
        if r in ex["out_of_scope_roots"]:
            stats["excepted"] += 1 + sum(p in ex["out_of_scope_root_files"] for p in manifest if p.startswith(r + "/"))
            continue
        nested = [n for n in roots if n.startswith(r + "/")]
        own = [p for p in manifest if p.startswith(r + "/") and not any(p.startswith(n + "/") for n in nested)]
        for p in own:
            sha = manifest[p][0]
            if p == r + "/README.md":
                if sha in readme_prefixes or sha in local_blobs:
                    stats["readmes"] += 1
                elif r in ex["adapted_readmes"]:
                    stats["excepted"] += 1
                else:
                    errors.append(f"subjects/{p}: official README not found as a local README prefix")
            elif sha in local_blobs:
                stats["files"] += 1
            elif (p in ex["excluded_files"] or p in ex["alternate_official_source_files"]
                  or p in ex["out_of_scope_root_files"]):
                stats["excepted"] += 1
            else:
                errors.append(f"subjects/{p}: official file missing (blob {sha[:10]})")

    for p, (sha, _) in manifest.items():
        if any(p.startswith(r + "/") for r in roots):
            continue
        if sha in local_blobs:
            stats["files"] += 1
        elif p in ex["upstream_infrastructure_files"]:
            stats["excepted"] += 1
        else:
            errors.append(f"subjects/{p}: official file outside any subject root is missing")

    for p in ex["excluded_files"]:
        name = pathlib.PurePosixPath(p).name
        if list(CUR.rglob(name)) or manifest[p][0] in local_blobs:
            errors.append(f"excluded official file is present in the repository: {p}")
    for p, info in ex["alternate_official_source_files"].items():
        for local, sha in info["local_blobs"].items():
            f = ROOT / local
            if not f.is_file() or blob(f.read_bytes()) != sha:
                errors.append(f"alternate-source file changed or missing: {local}")
    for e in errors:
        print("ERROR:", e)
    print(f"Official files: {stats['roots']} subject roots, {stats['readmes']} READMEs and "
          f"{stats['files']} other files verified, {stats['excepted']} recorded exceptions, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
