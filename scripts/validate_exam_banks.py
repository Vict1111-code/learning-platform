#!/usr/bin/env python3
"""Verify the Go/Rust/JS Piscine exam banks (2026-11-25) against pinned official blobs.

- every manifest file exists under piscine-<lang>/exams/<slug>/ and is byte-identical;
- every exam folder is listed in the manifest and linked from exams/README.md;
- no exam slug duplicates a quest exercise folder of the same Piscine;
- each Piscine's QUESTS.md links its exam bank.
"""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PISCINES = ROOT / "curriculum" / "00-Piscines"
MANIFEST = ROOT / "curriculum" / "RECOVERED-EXAM-BANKS-2026-11-25.json"


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    errors, files = [], 0
    for lang, bank in manifest["banks"].items():
        home = PISCINES / f"piscine-{lang}"
        exams = home / "exams"
        index = (exams / "README.md").read_text(encoding="utf-8") if (exams / "README.md").is_file() else ""
        quests = {d.name for q in home.glob("quest-*") for d in q.iterdir() if d.is_dir()}
        on_disk = {d.name for d in exams.iterdir() if d.is_dir()} if exams.is_dir() else set()
        for extra in sorted(on_disk - set(bank)):
            errors.append(f"{lang}: exam folder not in manifest: {extra}")
        for slug, entry in bank.items():
            if slug in quests:
                errors.append(f"{lang}: exam {slug} duplicates a quest exercise")
            if f"(./{slug}/README.md)" not in index:
                errors.append(f"{lang}: {slug} not linked from exams/README.md")
            for rel, expected in entry["files"].items():
                path = exams / slug / rel
                if not path.is_file():
                    errors.append(f"missing {path.relative_to(ROOT)}")
                elif blob_sha(path.read_bytes()) != expected:
                    errors.append(f"{path.relative_to(ROOT)}: official blob mismatch")
                files += 1
        if "(./exams/README.md)" not in (home / "QUESTS.md").read_text(encoding="utf-8"):
            errors.append(f"{lang}: QUESTS.md does not link the exam bank")
    for e in errors:
        print("ERROR:", e)
    counts = {k: len(v) for k, v in manifest["banks"].items()}
    print(f"Exam banks: {counts}, {files} official files verified, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
