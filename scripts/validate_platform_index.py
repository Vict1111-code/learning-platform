#!/usr/bin/env python3
"""Keep the platform's index honest about the curriculum it describes.

The platform renders from generated JSON. If the curriculum changes and the index is
not rebuilt, the platform silently shows stale content. This gate prevents that:

- rebuilding the index must reproduce the committed platform/data/curriculum-index.json
  byte for byte (run `python3 platform/build_index.py` after changing the curriculum);
- every Galaxy node must resolve to a file that exists on disk;
- the derived view model must agree with the index it was built from;
- the competency map must be current, use only the overview's own competency names, refer only to
  real Piscines and tracks, and leave every competency reachable at the top level;
- the knowledge library must be current and cover every guided page with skills, and every
  resource it lists must be cited by at least one item;
- the vendored official JS tests must match their manifest byte for byte, and the workspace index
  must be current and point only at tests that exist;
- the browser backend config may hold only a publishable key, never a secret or service-role key;
- the peer-audit data must be current and give every audited track project at least one
  required check, so no audit form can pass with nothing answered.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
INDEX = ROOT / "platform" / "data" / "curriculum-index.json"
VIEW = ROOT / "platform" / "data" / "galaxy-view.json"
PATH_FILE = ROOT / "platform" / "data" / "learning-path.json"
LIBRARY = ROOT / "platform" / "data" / "library.json"
COMPETENCIES = ROOT / "platform" / "data" / "competencies.json"
COMPETENCY_MAP = ROOT / "platform" / "data" / "competency-map.json"
AUDITS = ROOT / "platform" / "data" / "audits.json"
BACKEND = ROOT / "platform" / "js" / "backend.js"
WORKSPACE = ROOT / "platform" / "data" / "workspace.json"
AUDIT_MANIFEST = ROOT / "supabase" / "functions" / "audit" / "manifest.ts"
JS_TESTS = ROOT / "platform" / "tests" / "js"


def main() -> int:
    errors = []
    if not INDEX.is_file():
        print("ERROR: platform/data/curriculum-index.json is missing; run platform/build_index.py")
        return 1

    committed = INDEX.read_text(encoding="utf-8")
    committed_lib = LIBRARY.read_text(encoding="utf-8") if LIBRARY.is_file() else None
    committed_cmap = COMPETENCY_MAP.read_text(encoding="utf-8") if COMPETENCY_MAP.is_file() else None
    committed_audits = AUDITS.read_text(encoding="utf-8") if AUDITS.is_file() else None
    committed_ws = WORKSPACE.read_text(encoding="utf-8") if WORKSPACE.is_file() else None
    committed_man = AUDIT_MANIFEST.read_text(encoding="utf-8") if AUDIT_MANIFEST.is_file() else None
    subprocess.run([sys.executable, str(ROOT / "platform" / "build_index.py")],
                   check=True, capture_output=True, cwd=ROOT)
    rebuilt = INDEX.read_text(encoding="utf-8")
    if committed != rebuilt:
        INDEX.write_text(committed, encoding="utf-8")  # leave the tree as we found it
        errors.append("curriculum-index.json is stale; run `python3 platform/build_index.py` and commit")
    rebuilt_lib = LIBRARY.read_text(encoding="utf-8")
    if committed_lib is None:
        errors.append("platform/data/library.json is missing; run platform/build_index.py and commit")
    elif committed_lib != rebuilt_lib:
        LIBRARY.write_text(committed_lib, encoding="utf-8")
        errors.append("library.json is stale; run `python3 platform/build_index.py` and commit")

    rebuilt_audits = AUDITS.read_text(encoding="utf-8")
    if committed_audits is None:
        errors.append("platform/data/audits.json is missing; run platform/build_index.py and commit")
    elif committed_audits != rebuilt_audits:
        AUDITS.write_text(committed_audits, encoding="utf-8")
        errors.append("audits.json is stale; run `python3 platform/build_index.py` and commit")

    rebuilt_man = AUDIT_MANIFEST.read_text(encoding="utf-8")
    if committed_man != rebuilt_man:
        if committed_man is not None:
            AUDIT_MANIFEST.write_text(committed_man, encoding="utf-8")
        errors.append("supabase/functions/audit/manifest.ts is stale or missing; rebuild, commit, and redeploy the audit function")
    rebuilt_ws = WORKSPACE.read_text(encoding="utf-8")
    if committed_ws is None:
        errors.append("platform/data/workspace.json is missing; run platform/build_index.py and commit")
    elif committed_ws != rebuilt_ws:
        WORKSPACE.write_text(committed_ws, encoding="utf-8")
        errors.append("workspace.json is stale; run `python3 platform/build_index.py` and commit")

    index = json.loads(rebuilt)
    nodes = 0
    for b in index["galaxy"]["branches"]:
        for n in b["resolved_nodes"]:
            nodes += 1
            if not n["path"]:
                errors.append(f"galaxy node {b['id']}/{n['name']} resolves to no directory")
            elif not (ROOT / n["path"]).is_file():
                errors.append(f"galaxy node {b['id']}/{n['name']} points at a missing file: {n['path']}")

    # The recommended progression must keep pointing at real directories, and must not
    # silently drop a track or Piscine as the curriculum grows.
    if PATH_FILE.is_file():
        lp = json.loads(PATH_FILE.read_text(encoding="utf-8"))
        used_tracks, used_piscines = set(), set()
        for s in lp["core_sequence"]:
            if s["kind"] == "unmapped":
                if s.get("path"):
                    errors.append(f"learning path step {s['id']} is 'unmapped' but carries a path")
                continue
            if not s["path"] or not (ROOT / s["path"]).is_dir():
                errors.append(f"learning path step {s['id']} points at a missing directory: {s['path']}")
                continue
            (used_tracks if s["kind"] == "track" else used_piscines).add(pathlib.Path(s["path"]).name)
        for sp in lp["specialisation_stage"]["specialisations"]:
            for key in ("piscine", "track"):
                v = sp.get(key)
                if v is None:
                    continue
                if not (ROOT / v).is_dir():
                    errors.append(f"specialisation {sp['id']} {key} points at a missing directory: {v}")
                else:
                    (used_tracks if key == "track" else used_piscines).add(pathlib.Path(v).name)
        all_tracks = {p.name for p in (ROOT / "curriculum").glob("[01]*-*")
                      if p.is_dir() and p.name != "00-Piscines"}
        all_pis = {p.name for p in (ROOT / "curriculum" / "00-Piscines").glob("piscine-*")}
        for t in sorted(all_tracks - used_tracks):
            errors.append(f"track {t} appears nowhere in the recommended learning path")
        for p in sorted(all_pis - used_piscines):
            errors.append(f"piscine {p} appears nowhere in the recommended learning path")
    else:
        errors.append("platform/data/learning-path.json is missing")

    # Every exercise and project has a guide. If the index stops seeing one, a heading variant
    # was missed and the guide silently drops out of the Galaxy, dashboard and library.
    for p in index["piscines"]:
        for q in p["quests"]:
            for e in q["exercises"]:
                if not e["guide"]:
                    errors.append(f"index sees no guide in {e['path']}; check the resources heading")
    for t in index["tracks"]:
        for x in t["projects"]:
            if not x["guide"] and not x["reference"]:
                errors.append(f"index sees no guide in {x['path']}; check the resources heading")

    rebuilt_cmap = COMPETENCY_MAP.read_text(encoding="utf-8")
    if committed_cmap is None:
        errors.append("platform/data/competency-map.json is missing; run platform/build_index.py and commit")
    elif committed_cmap != rebuilt_cmap:
        COMPETENCY_MAP.write_text(committed_cmap, encoding="utf-8")
        errors.append("competency-map.json is stale; run `python3 platform/build_index.py` and commit")
    spec = json.loads(COMPETENCIES.read_text(encoding="utf-8"))
    cmap = json.loads(rebuilt_cmap)
    quote = spec["source"]["quote"].lower()
    units = {"piscine-" + p["slug"] for p in index["piscines"]} | {t["slug"] for t in index["tracks"]}
    for c in spec["competencies"]:
        # Names must stay the overview's own words; the mapping is ours, the names are not.
        if c["label"].lower() not in quote:
            errors.append(f"competency label is not quoted from the overview: {c['label']!r}")
        for u in c["units"]:
            if u not in units:
                errors.append(f"competency {c['id']} names a Piscine or track that does not exist: {u}")
    for c in cmap["competencies"]:
        if c["projects"] < spec["level_thresholds"]["demonstrated_min_projects"]:
            errors.append(f"competency {c['id']} maps too few track projects to ever reach 'Demonstrated'")
    if cmap["unmapped"]:
        errors.append(f"{len(cmap['unmapped'])} items build no competency, e.g. {cmap['unmapped'][0]}")
    th = spec["level_thresholds"]
    practised = next(l["rule"] for l in spec["levels"] if l["id"] == "practised")
    if f"At least {th['practised_min_items']} " not in practised or \
            {0.25: "a quarter", 0.5: "half"}.get(th["practised_min_fraction"], "?") not in practised:
        errors.append("the 'Practised' rule text no longer matches level_thresholds")

    lib = json.loads(rebuilt_lib)
    guided = {e["path"] for p in index["piscines"] for q in p["quests"] for e in q["exercises"] if e["guide"]}
    guided |= {x["path"] for t in index["tracks"] for x in t["projects"] if x["guide"]}
    in_lib = {i["p"] for i in lib["items"]}
    for p in sorted(guided - in_lib):
        errors.append(f"guided page missing from the library: {p}")
    for i in lib["items"]:
        if not i["skills"]:
            errors.append(f"library extracted no skills from {i['p']}; check its Skills section format")
    for r in lib["resources"]:
        if not r["by"]:
            errors.append(f"library resource cited by nothing: {r['u']}")
        if r["k"] == "internal" and not (ROOT / r["u"]).exists():
            errors.append(f"library resource points at a missing file: {r['u']}")

    audits = json.loads(rebuilt_audits)
    audited = {x["path"] for t in index["tracks"] for x in t["projects"] if x["audit"] and not x["reference"]}
    in_audits = [a["p"] for a in audits["projects"]]
    for p in sorted(audited - set(in_audits)):
        errors.append(f"audited project missing from audits.json: {p}")
    if len(in_audits) != len(set(in_audits)):
        errors.append("audits.json lists a project more than once")
    for a in audits["projects"]:
        if not (ROOT / a["a"]).is_file():
            errors.append(f"audits.json points at a missing audit file: {a['a']}")
        required = sum(1 for s in a["sections"] for q in s["q"] if not q.get("b")) + \
            sum(1 for s in a["sections"] if s.get("x") == 1)
        if not required:
            errors.append(f"audit of {a['n']} has no required check, so any review would pass; check its headings")
        for s in a["sections"]:
            if any(not q["t"].strip() for q in s["q"]):
                errors.append(f"audit of {a['n']} has an empty question in section {s['h']!r}")

    # Official tests are third-party originals: they must stay byte-identical to the pinned upstream.
    import hashlib
    manifest = json.loads((JS_TESTS / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    on_disk = {f.name for f in JS_TESTS.iterdir() if f.name != "SOURCE-MANIFEST.json"}
    for name in sorted(on_disk - set(manifest["files"])):
        errors.append(f"platform/tests/js/{name} is not in SOURCE-MANIFEST.json")
    for name, meta in sorted(manifest["files"].items()):
        f = JS_TESTS / name
        if not f.is_file():
            errors.append(f"platform/tests/js/{name} is listed in the manifest but missing")
        elif hashlib.sha256(f.read_bytes()).hexdigest() != meta["sha256"]:
            errors.append(f"platform/tests/js/{name} differs from the pinned upstream file")
    ws = json.loads(rebuilt_ws)
    for e in ws["exercises"]:
        if "test" in e and not (ROOT / e["test"]).is_file():
            errors.append(f"workspace exercise {e['n']} points at a missing test: {e['test']}")
        if not (ROOT / e["p"]).is_file():
            errors.append(f"workspace exercise {e['n']} points at a missing statement: {e['p']}")
    used = {pathlib.Path(e["test"]).name for e in ws["exercises"] if "test" in e}
    if ws["counts"]["exercises"] != index["counts"]["piscine_exercises"]:
        errors.append(f"workspace.json lists {ws['counts']['exercises']} exercises, the index has {index['counts']['piscine_exercises']}")
    for name in sorted(on_disk - used):
        errors.append(f"platform/tests/js/{name} is vendored but no exercise uses it")

    # Everything under platform/ is served to browsers. A secret key there would give anyone
    # full access to the database, bypassing row-level security.
    for f in sorted((ROOT / "platform").rglob("*")):
        if f.suffix in {".js", ".html", ".json"} and f.is_file():
            text = f.read_text(encoding="utf-8", errors="replace")
            if "sb_secret_" in text or '"role":"service_role"' in text or "service_role" in text and "eyJ" in text:
                errors.append(f"{f.relative_to(ROOT)} contains a secret Supabase key; only the publishable key may ship")
    if BACKEND.is_file():
        import re as _re
        key = _re.search(r"key:\s*'([^']*)'", BACKEND.read_text(encoding="utf-8"))
        if key and key.group(1) and not key.group(1).startswith("sb_publishable_"):
            errors.append("platform/js/backend.js: key must be a publishable key (sb_publishable_...)")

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
          f"{nodes} Galaxy nodes resolved, {lib['counts']['items']} library items, "
          f"{lib['counts']['resources']} resources, {len(cmap['competencies'])} competencies "
          f"({cmap['counts']['mapped']}/{cmap['counts']['items']} items mapped), "
          f"{audits['counts']['projects']} audit forms ({audits['counts']['required']} required questions), "
          f"{ws['counts']['exercises']} workspace exercises ({ws['counts']['browser']} run tests in the browser), "
          f"{len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
