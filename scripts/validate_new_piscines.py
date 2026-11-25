#!/usr/bin/env python3
"""Verify the Java, DevOps and AI.GO Piscines, 15-Java and Cloud DevOps additions (2026-11-25).

- every file in curriculum/RECOVERED-NEW-PISCINES-2026-11-25.json is byte-identical to its official blob;
- each new Piscine has QUESTS.md, exams/README.md and raids/README.md, and QUESTS.md links them;
- every quest/exam/raid/variant folder on disk is in the manifest (no unrecorded content);
- every quest exercise is linked from its quest README, every exam from exams/README.md,
  every raid from raids/README.md, every Java project from 15-Java/INDEX.md;
- linked-not-copied exercises resolve to an existing README.
"""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CUR = ROOT / "curriculum"
MANIFESTS = [CUR / "RECOVERED-NEW-PISCINES-2026-11-25.json", CUR / "RECOVERED-JS-NODE-AND-LEGACY-2026-11-25.json",
             CUR / "RECOVERED-GO-QUEST01-ADDITIONS-2026-11-25.json"]
PISCINES = ("java", "devops", "ai-go", "legacy-beginner")
JS_BOUNDARY = b"\n\n---\n\n## Reconstruction learning guide"


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def main() -> int:
    manifests = [json.loads(p.read_text(encoding="utf-8")) for p in MANIFESTS]
    m = {"subjects": [s for x in manifests for s in x["subjects"]],
         "linked_not_copied": {k: v for x in manifests for k, v in x.get("linked_not_copied", {}).items()}}
    errors, files = [], 0
    local_paths = set()
    for s in m["subjects"]:
        base = ROOT / s["local_path"]
        local_paths.add(base)
        for rel, expected in s["files"].items():
            p = base / rel
            if not p.is_file():
                errors.append(f"missing {p.relative_to(ROOT)}")
                continue
            data = p.read_bytes()
            if rel == "README.md" and s.get("guide"):
                if data.count(JS_BOUNDARY) != 1:
                    errors.append(f"{p.relative_to(ROOT)}: expected one editorial guide boundary")
                    continue
                data = data.split(JS_BOUNDARY, 1)[0]
            if blob_sha(data) != expected:
                errors.append(f"{p.relative_to(ROOT)}: official blob mismatch")
            files += 1
        nav = {"quest-exercise": base.parent / "README.md", "exam": base.parent / "README.md",
               "raid": base.parent / "README.md", "source-variant": base.parent / "README.md"}.get(s["role"])
        if s["role"] == "track-project":
            nav = base.parent / "INDEX.md"
        text = nav.read_text(encoding="utf-8") if nav and nav.is_file() else ""
        if f"(./{base.name}/README.md)" not in text and f"`{base.name}`" not in text:
            errors.append(f"{s['local_path']}: not linked from {nav.relative_to(ROOT) if nav else '?'}")
    for key in PISCINES:
        home = CUR / "00-Piscines" / f"piscine-{key}"
        quests = (home / "QUESTS.md").read_text(encoding="utf-8") if (home / "QUESTS.md").is_file() else ""
        if not home.is_dir():
            errors.append(f"missing piscine-{key}")
            continue
        for part in ("exams", "raids"):
            if not (home / part / "README.md").is_file():
                errors.append(f"piscine-{key}: missing {part}/README.md")
            if f"(./{part}/README.md)" not in quests:
                errors.append(f"piscine-{key}: QUESTS.md does not link {part}/")
        for d in [*home.glob("quest-*/*"), *home.glob("exams/*"), *home.glob("raids/*"), *home.glob("source-variants/*")]:
            if d.is_dir() and d not in local_paths:
                errors.append(f"unrecorded folder {d.relative_to(ROOT)}")
    for d in (CUR / "15-Java").iterdir():
        if d.is_dir() and d not in local_paths:
            errors.append(f"unrecorded folder {d.relative_to(ROOT)}")
    for official, note in m["linked_not_copied"].items():
        slug = official.rsplit("/", 1)[1]
        target = CUR / "00-Piscines" / "piscine-go" / "quest-01-tooling-and-first-programs" / slug / "README.md"
        if not target.is_file():
            errors.append(f"linked exercise missing: {target.relative_to(ROOT)}")
    for e in errors:
        print("ERROR:", e)
    roles = {}
    for s in m["subjects"]:
        roles[s["role"]] = roles.get(s["role"], 0) + 1
    print(f"New Piscines: {roles}, {files} official files verified, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
