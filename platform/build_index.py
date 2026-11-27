#!/usr/bin/env python3
"""Build the platform's curriculum index from the repository itself.

Single source of truth: the curriculum tree and its committed manifests. Nothing here
invents content — every field is read from disk, so the index cannot drift from the
curriculum it describes.

Outputs: platform/data/curriculum-index.json, galaxy-view.json, library.json,
         competency-map.json, audits.json, workspace.json
curriculum-index.json:
  piscines[]  slug, label, quests[] with exercise names, exam/raid counts
  tracks[]    slug, label, projects[] with guide/audit flags
  galaxy      the transcribed branch topology, joined to the resolved local paths
"""
import hashlib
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
LIBRARY = ROOT / "platform" / "data" / "library.json"
COMPETENCIES = ROOT / "platform" / "data" / "competencies.json"
COMPETENCY_MAP = ROOT / "platform" / "data" / "competency-map.json"
AUDITS = ROOT / "platform" / "data" / "audits.json"
AUDIT_MANIFEST = ROOT / "supabase" / "functions" / "audit" / "manifest.ts"
WORKSPACE = ROOT / "platform" / "data" / "workspace.json"
JS_TESTS = ROOT / "platform" / "tests" / "js"
# Piscines whose exercises are written in JavaScript and tested by the official js/tests runner.
JS_PISCINES = ("js", "legacy-beginner", "ai-go")
# Piscine guides repeat boilerplate in their stack and outcome fields, so only these are searched.
PISCINE_FIELDS = {"concepts", "focus"}
# Most guides title the section "Learning Resources"; the AI, Blockchain, Flutter, UI and UX
# Piscine guides title it "Curated Learning Resources". Both are the same guide section.
GUIDE = re.compile(r"^#{2,3} (?:Curated )?Learning Resources", re.M)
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


SKILLS_HEAD = re.compile(r"^#{2,3} Skills, Tech Stack & Concepts\s*$", re.M)
RES_HEAD = re.compile(r"^#{2,3} (?:Curated )?Learning Resources\s*$", re.M)
LABELLED = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
INLINE_LABEL = re.compile(r"\*\*([^*]{1,40}?):\*\*")
# Guides spell the same field many ways ("Concepts", "Core skills and concepts", ...).
# Grouping is by keyword only; the original label is kept next to every value.
GROUPS = (("stack", "stack"), ("prerequisite", "prereq"), ("difficulty", "level"), ("level", "level"),
          ("concept", "concepts"), ("skill", "concepts"), ("outcome", "outcome"),
          ("objective", "outcome"), ("expected learning", "outcome"), ("focus", "focus"))


def group_of(label):
    low = label.lower()
    return next((g for k, g in GROUPS if k in low), "other")


def section(text, head):
    """Body under a guide heading, up to the next heading of any level or a rule."""
    m = head.search(text)
    if not m:
        return ""
    body = text[m.end():]
    end = re.search(r"^(#{1,6} |---\s*$)", body, re.M)
    return body[:end.start()] if end else body


def build_library(piscines, tracks):
    """Index what the guides already say: skills per item, and every cited resource."""
    items, resources, by_key = [], [], {}
    targets = []
    for p in piscines:
        for qi, q in enumerate(p["quests"], 1):
            for e in q["exercises"]:
                targets.append((e, f"{p['label']} Piscine · Quest {qi}", "piscine-" + p["slug"]))
    for t in tracks:
        for x in t["projects"]:
            targets.append((x, t["label"], t["slug"]))

    for entry, ctx, unit in targets:
        if not entry["guide"]:
            continue
        path = ROOT / entry["path"]
        text = path.read_text(encoding="utf-8", errors="replace")
        skills = []
        for line in section(text, SKILLS_HEAD).splitlines():
            line = line.strip()
            m = LABELLED.match(line)
            if m:
                if m.group(2):
                    skills.append([group_of(m.group(1)), m.group(1), m.group(2)])
                continue
            if not line or line.startswith(("- ", "|", ">")):
                continue
            # Prose style: "Go, iteration and testing. **Focus:** Count letters ..." — the
            # text before the first inline label is the overview, each label its own field.
            parts = INLINE_LABEL.split(line)
            if parts[0].strip():
                skills.append(["concepts", "Overview", parts[0].strip()])
            for label, value in zip(parts[1::2], parts[2::2]):
                if value.strip():
                    skills.append([group_of(label), label, value.strip()])
        res_ids = []
        for line in section(text, RES_HEAD).splitlines():
            if not line.lstrip().startswith("- "):
                continue
            m = LINK.search(line)
            if not m:
                continue
            title, url = m.group(1).strip(), m.group(2)
            if re.match(r"https?://", url):
                kind, key = "external", url.rstrip("/")
            else:
                target = (path.parent / url.split("#", 1)[0]).resolve()
                if not target.exists():
                    continue  # broken relative links are reported by validate_relative_links.py
                url = str(target.relative_to(ROOT))
                kind, key = "internal", url
            if key not in by_key:
                host = re.sub(r"^www\.", "", url.split("/")[2]) if kind == "external" else "this repository"
                by_key[key] = len(resources)
                resources.append({"u": url, "titles": {}, "host": host, "k": kind, "by": []})
            r = resources[by_key[key]]
            r["titles"][title] = r["titles"].get(title, 0) + 1
            if len(items) not in r["by"]:
                r["by"].append(len(items))
                res_ids.append(by_key[key])
        item = {"n": path.parent.name, "p": entry["path"], "ctx": ctx, "unit": unit,
                "skills": skills, "res": res_ids}
        if not unit.startswith("piscine-"):
            # Track projects are what a portfolio shows, so keep the statement's own title.
            head = re.search(r"^#{1,2} (.+?)\s*$", text, re.M)
            title = head.group(1).strip() if head else path.parent.name
            item["title"] = re.sub(r"^Project Title:\s*", "", title)  # one statement labels its heading
        items.append(item)

    for r in resources:
        # Most-used link text wins; ties go to the alphabetically first, so builds are stable.
        r["t"] = sorted(r.pop("titles").items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
    return {
        "generated": "from platform/build_index.py — extracted from the guides' own sections",
        "counts": {"items": len(items), "resources": len(resources),
                   "external": sum(r["k"] == "external" for r in resources),
                   "internal": sum(r["k"] == "internal" for r in resources),
                   "citations": sum(len(r["by"]) for r in resources)},
        "items": items, "resources": resources,
    }


FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,6}) +(.*?)\s*$")
# Sections titled Bonus, or marked (Optional) as in two AI audits, hold questions that never fail a review.
OPTIONAL = re.compile(r"bonus|\(optional\)", re.I)


def parse_audit(text):
    """Split an audit file into sections of questions, keeping the text around each question.

    01Edu audits put each question on a level-6 heading and the steps to try (commands,
    expected output) on level-5 headings, text and code blocks above it. Headings of level
    1-4 open a section such as Functional or Bonus. Lines inside code blocks are never read
    as headings, because several audits show Python comments there. A question is a bonus
    when it starts with '+' or sits in a section titled Bonus or marked (Optional).

    Returns (intro, sections). Each section is {h, q: [{t, c?, b?}], after?}: 'c' is the text
    before a question, 'after' the text that follows the section's last question. Some audits,
    mostly in the AI track, state a section's criteria only as text ("The question 1 is
    validated if ..."); such a section has no questions here and keeps its text in 'after'.
    """
    intro, sections, ctx, fenced = "", [], [], False
    body = lambda: "\n".join(ctx).strip("\n") if "".join(ctx).strip() else ""

    def flush():
        nonlocal intro
        if body():
            if sections:
                sections[-1]["after"] = body()
            else:
                intro = body()

    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
            ctx.append(line)
            continue
        m = None if fenced else HEADING.match(line)
        if m and len(m.group(1)) <= 4:
            flush()
            ctx = []
            if sections and not sections[-1]["q"] and "after" not in sections[-1]:
                sections[-1]["h"] = m.group(2)      # an empty section is replaced, not kept
            else:
                sections.append({"h": m.group(2), "q": []})
        elif m and len(m.group(1)) == 6:
            if not sections:
                sections.append({"h": "", "q": []})
            sec = sections[-1]
            q = m.group(2)
            item = {"t": q.lstrip("+").strip()}
            if body():
                item["c"] = body()
            if q.startswith("+") or OPTIONAL.search(sec["h"]):
                item["b"] = 1
            sec["q"].append(item)
            ctx = []
        else:
            ctx.append(line)
    flush()
    sections = [s for s in sections if s["q"] or s.get("after")]
    for s in sections:
        # Criteria written as level-5 lines with no question to answer: the platform adds one
        # check so the section can be recorded. Plain explanatory text gets no check.
        if not s["q"] and re.search(r"^##### ", s["after"], re.M):
            s["x"] = 2 if OPTIONAL.search(s["h"]) else 1     # 2: the added check is a bonus
    return intro, sections


def build_audits(tracks, library):
    """Audit checklists of every track project, as data the peer-audit page turns into forms."""
    # Titles come from the library, which already reads each statement's own heading.
    titles = {i["p"]: i["title"] for i in library["items"] if "title" in i}
    projects = []
    for t in tracks:
        for x in t["projects"]:
            if x["reference"] or not x["audit"]:
                continue
            path = CUR.parent / x["path"]
            audit = path.parent / "audit" / "README.md"
            raw = audit.read_bytes()
            intro, sections = parse_audit(raw.decode("utf-8"))
            # Fingerprint of the questions exactly as served, so the "Audit me" server function can
            # check that a browser sent the real audit (see supabase/functions/audit/manifest.json).
            qh = hashlib.sha256(json.dumps(sections, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
            entry = {"n": x["name"], "title": titles.get(x["path"], x["name"]), "qh": qh,
                     "track": t["label"], "p": x["path"], "a": str(audit.relative_to(CUR.parent)),
                     # Results recorded against one version of an audit are flagged if it changes.
                     "v": hashlib.sha256(raw).hexdigest()[:12], "sections": sections}
            if intro:
                entry["intro"] = intro
            projects.append(entry)
    qs = [q for p in projects for s in p["sections"] for q in s["q"]]
    added = sum(1 for p in projects for s in p["sections"] if s.get("x"))
    return {
        "schema": 1,
        "generated_from": "every track project's audit/README.md; see parse_audit() in platform/build_index.py",
        "pass_rule": "A review passes when every required question is answered Yes. Bonus questions, "
                     "marked '+' or listed under a Bonus section, are recorded but never fail a review. "
                     "This is the platform's rule, applied to the questions as written in each audit file. "
                     "A section that states its criteria only as text, on level-5 lines with no question, "
                     "gets one required check added by the platform and labelled as such: does the work "
                     "meet this section's criteria?",
        "counts": {"projects": len(projects), "questions": len(qs),
                   "required": sum(1 for q in qs if not q.get("b")), "bonus": sum(1 for q in qs if q.get("b")),
                   "platform_checks": added},
        "projects": projects,
    }


# Default solution file for exercises without official tests, per Piscine. A statement that names
# the exercise's own file (e.g. "hello.sh") overrides it; learners can still edit the path.
SOLUTION_EXT = {"go": "go", "rust": "rs", "java": "java", "js": "js", "legacy-beginner": "js", "ai-go": "js",
                "ai": "py", "devops": "sh", "flutter": "dart", "blockchain": "js", "ui": "md", "ux": "md"}
# How statements name the file to hand in, most explicit first: an "Expected files" section;
# "create the script / a file named `name.ext`" (an extension is required, so folders like `ex00`
# are not mistaken for files); then "create a file `name`" (any name, e.g. `mastertheLS`), but not
# "save it in a file `out.txt`", which names an output, nor "a json file `x`", which names an input.
EXPECTED_FILES = re.compile(r"^#{2,4}\s*Expected files?\s*$(.*?)(?=^#{1,4}\s|\Z)", re.M | re.S | re.I)
CREATE_NAMED = re.compile(r"\b(?:create|named|called)\s+(?:(?:a|an|the)\s+)?(?:(?:[\w-]+\s+)?(?:file|script|program)\s+)?(?:named\s+|called\s+)?`([A-Za-z0-9_.\-/]{1,60}\.[A-Za-z0-9]{1,6})`", re.I)
FILE_WORD = re.compile(r"\b(?:a|the)?\s*file\s+(?:named\s+|called\s+)?`([A-Za-z0-9_.\-/]{1,60})`", re.I)
# Words just before "file `x`" that mean x is an input or an output, not the hand-in.
NOT_HAND_IN = re.compile(r"\b(?:save|saves|saved|append|appends|redirect|output|results?|read|reads|from|of|json|text|csv|existing|provided|given|receive|receives)\b[^.`]{0,12}$", re.I)


def named_solution_file(statement):
    m = EXPECTED_FILES.search(statement)
    if m:
        for a, b in re.findall(r"`([A-Za-z0-9_.\-/]+\.[A-Za-z0-9]+)`|^\s*[-*]\s+([A-Za-z0-9_.\-/]+\.[A-Za-z0-9]+)\s*$", m.group(1), re.M):
            return a or b
    found = [m.group(1) for m in CREATE_NAMED.finditer(statement)]
    found += [m.group(1) for m in FILE_WORD.finditer(statement)
              if not NOT_HAND_IN.search(statement[max(0, m.start() - 40):m.start()])]
    for name in found:
        if not name.startswith(("-", "/")) and ".." not in name:
            return name
    return None


STATEMENT_END = re.compile(r"^## (?:Overview|Learning Objectives|Prerequisites|Skills, Tech Stack|"
                           r"Reconstruction learning guide|(?:Curated )?Learning Resources)", re.M)


def build_workspace(piscines):
    """Every Piscine exercise the workspace can open. Exercises with an official 01Edu test run it
    (function / inline mode in the browser, node mode locally); the rest have mode "none" and are
    completed with a checklist plus a solution saved to GitHub."""
    manifest = json.loads((JS_TESTS / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    items = []
    for p in piscines:
        ext = SOLUTION_EXT.get(p["slug"], "txt")
        for q in p["quests"]:
            for e in q["exercises"]:
                mode, why, test = "none", "", None
                if p["slug"] in JS_PISCINES:
                    for suffix, m in (("_test.js", "function"), (".json", "inline"), ("_test.mjs", "node")):
                        f = JS_TESTS / f"{e['name']}{suffix}"
                        if f.is_file():
                            mode, test = m, f
                            break
                if mode == "node":
                    why = "These tests run under Node with Puppeteer, which a browser cannot do."
                elif mode == "function" and re.search(r"^import ", test.read_text(encoding="utf-8"), re.M):
                    mode, why = "node", "These tests read files through Node's fs module."
                statement = STATEMENT_END.split((ROOT / e["path"]).read_text(encoding="utf-8"))[0]
                named = re.search(r"`(" + re.escape(e["name"]) + r"\.[a-z]{1,6})`", statement)
                stated = named_solution_file(statement)
                if test is not None and p["slug"] in JS_PISCINES:
                    file = f"{e['name']}.js"                      # the official tester's layout
                elif stated:
                    file = stated if "/" in stated else f"{e['name']}/{stated}"
                elif named:
                    file = f"{e['name']}/{named.group(1)}"
                else:
                    file = f"{e['name']}/{e['name']}.{ext}"
                item = {"n": e["name"], "p": e["path"], "piscine": p["label"], "ps": p["slug"], "quest": q["title"],
                        "mode": mode, "file": file}
                if test is not None:
                    item["test"] = str(test.relative_to(ROOT))
                if why:
                    item["why"] = why
                if (ROOT / e["path"]).parent.joinpath("audit", "README.md").is_file():
                    item["audit"] = str((ROOT / e["path"]).parent.joinpath("audit", "README.md").relative_to(ROOT))
                items.append(item)
    return {
        "schema": 2,
        "generated_from": "curriculum Piscines; tests from platform/tests/js (official 01Edu tests, see its SOURCE-MANIFEST.json)",
        "source": manifest["source"],
        "counts": {"exercises": len(items),
                   "with_tests": sum(1 for i in items if "test" in i),
                   "browser": sum(1 for i in items if i["mode"] in ("function", "inline")),
                   "node_only": sum(1 for i in items if i["mode"] == "node"),
                   "checklist": sum(1 for i in items if i["mode"] == "none")},
        "exercises": items,
    }


def unit_order(lp):
    """Rank Piscines and tracks in the owner's recommended order, specialisations last."""
    order = [pathlib.Path(x["path"]).name for x in lp["core_sequence"] if x["path"]]
    for sp in lp["specialisation_stage"]["specialisations"]:
        order += [pathlib.Path(sp[k]).name for k in ("piscine", "track") if sp.get(k)]
    return {u: n for n, u in enumerate(order)}


def build_competency_map(library, lp):
    """Map library items to the overview's competencies using the rules in competencies.json.

    The rules are editorial inference; each mapping records the rule that produced it.
    """
    spec = json.loads(COMPETENCIES.read_text(encoding="utf-8"))
    rank = unit_order(lp)
    items = library["items"]
    order = sorted(range(len(items)), key=lambda n: (rank.get(items[n]["unit"], 999), n))
    texts = []
    for it in items:
        project = not it["unit"].startswith("piscine-")
        fields = [s[2] for s in it["skills"] if (s[0] != "prereq" if project else s[0] in PISCINE_FIELDS)]
        text = " ".join([re.sub(r"[-_]", " ", it["n"])] + fields).lower()
        texts.append(re.sub(r"https?://\S+", " ", text))  # a URL is not a topic
    out, mapped = [], set()
    for c in spec["competencies"]:
        pats = [(k, re.compile(r"(?<![\w/-])" + re.escape(k.lower()) + r"(?![\w-])")) for k in c["keywords"]]
        hits = []
        for n in order:
            it = items[n]
            if it["unit"] in c["units"]:
                why = "unit"
            elif c.get("track_projects") and not it["unit"].startswith("piscine-"):
                why = "project"
            else:
                why = next(("keyword: " + k for k, p in pats if p.search(texts[n])), None)
            if why:
                hits.append([n, why])
                mapped.add(n)
        out.append({"id": c["id"], "label": c["label"], "items": hits,
                    "projects": sum(1 for n, _ in hits if not items[n]["unit"].startswith("piscine-"))})
    return {
        "generated": "from platform/build_index.py — rules in data/competencies.json applied to data/library.json",
        "counts": {"items": len(items), "mapped": len(mapped), "unmapped": len(items) - len(mapped),
                   "competencies": len(out)},
        "unmapped": [items[n]["p"] for n in range(len(items)) if n not in mapped],
        "competencies": out,
    }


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

    library = build_library(piscines, tracks)
    LIBRARY.write_text(json.dumps(library, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")

    cmap = build_competency_map(library, json.loads(LEARNING_PATH.read_text(encoding="utf-8")))
    COMPETENCY_MAP.write_text(json.dumps(cmap, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")

    workspace = build_workspace(piscines)
    WORKSPACE.write_text(json.dumps(workspace, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")

    audits = build_audits(tracks, library)
    AUDITS.write_text(json.dumps(audits, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    # Compact on purpose: "<track>/<project>" -> first 32 hex of the questions' SHA-256 (128 bits).
    AUDIT_MANIFEST.write_text(
        "// Generated by platform/build_index.py from platform/data/audits.json. Do not edit.\n"
        "// \"<track>/<project>\" -> first 32 hex of the SHA-256 of that project's audit questions.\n"
        "export const MANIFEST: Record<string, string> = "
        + json.dumps({a["p"][len("curriculum/"):-len("/README.md")]: a["qh"][:32] for a in audits["projects"]}, separators=(",", ":"))
        + ";\n", encoding="utf-8")

    print(json.dumps(index["counts"], indent=1))
    print("competencies:", json.dumps(cmap["counts"]))
    print("library:", json.dumps(library["counts"]))
    print("audits:", json.dumps(audits["counts"]))
    print("workspace:", json.dumps(workspace["counts"]))
    if unresolved:
        print("Galaxy nodes with no matching project directory:")
        for u in unresolved:
            print("  ", u)
    return 0


if __name__ == "__main__":
    sys.exit(main())
