#!/usr/bin/env python3
"""Keep the platform's index honest about the curriculum it describes.

The platform renders from generated JSON. If the curriculum changes and the index is
not rebuilt, the platform silently shows stale content. This gate prevents that:

- rebuilding the index must reproduce the committed platform/data/curriculum-index.json
  byte for byte (run `python3 platform/build_index.py` after changing the curriculum);
- every Galaxy node must resolve to a file that exists on disk;
- the derived view model must agree with the index it was built from.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
INDEX = ROOT / "platform" / "data" / "curriculum-index.json"
VIEW = ROOT / "platform" / "data" / "galaxy-view.json"


def main() -> int:
    errors = []
    if not INDEX.is_file():
        print("ERROR: platform/data/curriculum-index.json is missing; run platform/build_index.py")
        return 1

    committed = INDEX.read_text(encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "platform" / "build_index.py")],
                   check=True, capture_output=True, cwd=ROOT)
    rebuilt = INDEX.read_text(encoding="utf-8")
    if committed != rebuilt:
        INDEX.write_text(committed, encoding="utf-8")  # leave the tree as we found it
        errors.append("curriculum-index.json is stale; run `python3 platform/build_index.py` and commit")

    index = json.loads(rebuilt)
    nodes = 0
    for b in index["galaxy"]["branches"]:
        for n in b["resolved_nodes"]:
            nodes += 1
            if not n["path"]:
                errors.append(f"galaxy node {b['id']}/{n['name']} resolves to no directory")
            elif not (ROOT / n["path"]).is_file():
                errors.append(f"galaxy node {b['id']}/{n['name']} points at a missing file: {n['path']}")

    if VIEW.is_file():
        view = json.loads(VIEW.read_text(encoding="utf-8"))
        if view.get("counts") != index["counts"]:
            errors.append("galaxy-view.json counts disagree with curriculum-index.json; rebuild it")
        vn = sum(len(b["nodes"]) for b in view["branches"])
        if vn != nodes:
            errors.append(f"galaxy-view.json has {vn} nodes, index has {nodes}")
    else:
        errors.append("platform/data/galaxy-view.json is missing")

    for e in errors:
        print("ERROR:", e)
    print(f"Platform index: {index['counts']['piscines']} Piscines, {index['counts']['tracks']} tracks, "
          f"{nodes} Galaxy nodes resolved, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
