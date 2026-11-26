#!/usr/bin/env python3
"""Build the platform's curriculum index from the repository itself.

Single source of truth: the curriculum tree and its committed manifests. Nothing here
invents content — every field is read from disk, so the index cannot drift from the
curriculum it describes.

Output: platform/data/curriculum-index.json
  piscines[]  slug, label, quests[] with exercise names, exam/raid counts
  tracks[]    slug, label, projects[] with guide/audit flags
  galaxy      the transcribed branch topology, joined to the resolved local paths
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CUR = ROOT / "curriculum"
OUT = ROOT / "platform" / "data" / "curriculum-index.json"
VIEW = ROOT / "platform" / "data" / "galaxy-view.json"
TOPOLOGY = ROOT / "platform" / "data" / "galaxy-topology.json"
LEARNING_PATH = ROOT / "platform" / "data" / "learning-path.json"
GUIDE = re.compile(r"^#{2,3} Learning Resources", re.M)
# Directories that live beside projects but are shared reference material, not work to complete.
REFERENCE_DIRS = {"good-practices"}

PISCINE_LABELS = {
    "go": "Go", "js": "JavaScript", "rust": "Rust", "ai": "AI", "flutter": "Flutter",
    "blockchain": "Blockchain", "ui": "UI", "ux": "UX", "java": "Java",
    "devops": "DevOps", "ai-go": "AI.GO", "legacy-beginner": "Legacy Beginner",
}


def has_guide(path):
    return bool(GUIDE.search(path.read_text(encoding="utf-8", errors="replace")))


def quest_title(readme):
    for line in readme.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return None


def build_piscines():
    out = []
    for d in sorted((CUR / "00-Piscines").glob("piscine-*")):
        slug = d.name[len("piscine-"):]
        quests = []
        for q in sorted(d.glob("quest-*")):
            if not q.is_dir():
                continue
            readme = q / "README.md"
            exercises = []
            for ex in sorted(p for p in q.iterdir() if p.is_dir()):
                r = ex / "README.md"
                if r.is_file():
                    exercises.append({"name": ex.name, "path": str(r.relative_to(ROOT)),
                                      "guide": has_guide(r)})
            quests.append({
                "dir": q.name,
                "title": quest_title(readme) if readme.is_file() else q.name,
                "exercises": exercises,
            })
        out.append({
            "slug": slug, "label": PISCINE_LABELS.get(slug, slug), "path": str(d.relative_to(ROOT)),
            "quests": quests,
            "exercise_count": sum(len(q["exercises"]) for q in quests),
            "exams": len([p for p in (d / "exams").iterdir() if p.is_dir()]) if (d / "exams").is_dir() else 0,
            "raids": len([p for p in (d / "raids").iterdir() if p.is_dir()]) if (d / "raids").is_dir() else 0,
        })
    return out


def build_tracks():
    out = []
    dirs = sorted([p for p in CUR.glob("0[1-9]-*")] + [p for p in CUR.glob("1[0-5]-*")])
    for d in dirs:
        projects = []
        for p in sorted(x for x in d.iterdir() if x.is_dir()):
            if p.name.startswith("_") or p.name == "audit":
                continue
            r = p / "README.md"
            if not r.is_file():
                continue
            projects.append({
                "name": p.name, "path": str(r.relative_to(ROOT)),
                "guide": has_guide(r), "audit": (p / "audit" / "README.md").is_file(),
                # Shared reference documents are not graded projects: they carry no audit and
                # nothing to complete, so they must not be counted or tracked as work.
                "reference": p.name in REFERENCE_DIRS,
            })
        out.append({
            "slug": d.name, "label": d.name.split("-", 1)[1].replace("-", " "),
            "path": str(d.relative_to(ROOT)), "projects": projects,
            "project_count": sum(1 for x in projects if not x["reference"]),
            "reference_count": sum(1 for x in projects if x["reference"]),
        })
    return out


def main() -> int:
    topo = json.loads(TOPOLOGY.read_text(encoding="utf-8"))
    piscines = build_piscines()
    tracks = build_tracks()
    by_track = {t["slug"]: t for t in tracks}

    unresolved = []
    for b in topo["branches"]:
        track = by_track.get(b.get("track"))
        known = {p["name"]: p for p in track["projects"]} if track else {}
        resolved = []
        for n in b["nodes"]:
            proj = known.get(n)
            resolved.append({"name": n, "path": proj["path"] if proj else None,
                             "guide": bool(proj and proj["guide"]),
                             "audit": bool(proj and proj["audit"])})
            if not proj:
                unresolved.append(f"{b['id']}/{n}")
        b["resolved_nodes"] = resolved

    index = {
        "schema": 1,
        "generated_from": "curriculum/ tree and committed manifests; see platform/build_index.py",
        "counts": {
            "piscines": len(piscines),
            "piscine_exercises": sum(p["exercise_count"] for p in piscines),
            "tracks": len(tracks),
            "track_projects": sum(t["project_count"] for t in tracks),
            "galaxy_branches": len(topo["branches"]),
            "galaxy_nodes": sum(len(b["nodes"]) for b in topo["branches"]),
            "galaxy_nodes_unresolved": len(unresolved),
        },
        "piscines": piscines,
        "tracks": tracks,
        "galaxy": topo,
    }
    OUT.write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    # Compact view model the page fetches, derived from the same build so the two cannot drift.
    view = {
        "generated": "from platform/build_index.py",
        "source_note": topo["source"],
        "branches": [{
            "id": b["id"], "label": b["label"], "ring": b["ring"], "track": b.get("track"),
            "piscine": b.get("piscine"), "a0": b["angle_start"], "a1": b["angle_end"], "r": b["radius"],
            "nodes": [{"n": n["name"], "p": n["path"], "g": n["guide"], "a": n["audit"]}
                      for n in b["resolved_nodes"]],
        } for b in topo["branches"]],
        "piscines": topo["piscine_nodes"],
        "path": json.loads(LEARNING_PATH.read_text(encoding="utf-8")),
        "counts": index["counts"],
        "piscine_meta": {p["slug"]: {"label": p["label"], "ex": p["exercise_count"],
                                     "quests": len(p["quests"]), "exams": p["exams"], "raids": p["raids"]}
                         for p in piscines},
        "track_meta": {t["slug"]: {"label": t["label"], "projects": t["project_count"]} for t in tracks},
    }
    VIEW.write_text(json.dumps(view, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")

    print(json.dumps(index["counts"], indent=1))
    if unresolved:
        print("Galaxy nodes with no matching project directory:")
        for u in unresolved:
            print("  ", u)
    return 0


if __name__ == "__main__":
    sys.exit(main())
