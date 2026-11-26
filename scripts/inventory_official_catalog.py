#!/usr/bin/env python3
"""Content-based inventory of pinned official 01-edu/public subjects vs curriculum/.

Unlike the 2026-11-06 name diff (801 top-level directory names only), this
inventory enumerates every official subject root (any directory under
subjects/ holding a README.md outside audit/, including nested roots such as
java/piscine/<x> or devops/<x>) and matches each one by CONTENT:

  present-exact    official README bytes are a byte prefix of a local README
                   (the repo's "original prefix + editorial guide" convention)
  present-adapted  whitespace-normalised official README text is contained in a
                   local README, or another original non-image file of the root
                   (audit, runner, asset) has an identical Git blob in curriculum/
  name-collision   a local directory has the same slug but no original content
                   matches; treat as a DIFFERENT subject until reviewed
  absent           no name and no content match anywhere in curriculum/

Absent and name-collision roots get a `candidate_group` (heuristic: parent
folder, official js/dom/sh test membership, code-fence language, audit/
presence). These are review queues, NOT certified Galaxy omissions.

Inputs (fetch once; all verified against the pinned tree):
  gh api repos/01-edu/public/git/trees/<subjects-tree-sha>?recursive=1 > official-tree.json
  gh api repos/01-edu/public/git/trees/<js|dom|sh-tree-sha>?recursive=1 > tree-<js|dom|sh>.json
  curl -sL https://codeload.github.com/01-edu/public/tar.gz/<commit> \
      | tar -xz --wildcards '*/subjects/*.md'      # -> <extract>/subjects

Usage:
  python3 scripts/inventory_official_catalog.py --official-tree official-tree.json \
      --tests-dir <dir with tree-js.json tree-dom.json tree-sh.json> \
      --subjects-md <extract>/subjects --out curriculum/OFFICIAL-SUBJECT-INVENTORY-<date>.json
"""
import argparse
import collections
import hashlib
import json
import os
import re
import subprocess
import sys

OFFICIAL_COMMIT = "cf255dd85e85da3dfd55aee4873c89b25c14b04c"
SUBJECTS_TREE = "b78ec066b3c1123fc72c65d983aa5190c3f29d79"
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def norm(data: bytes) -> bytes:
    return re.sub(rb"\s+", b" ", data).strip()


def test_names(path, pattern):
    tree = json.load(open(path))["tree"]
    return {re.sub(pattern, "", os.path.basename(e["path"])) for e in tree if e["type"] == "blob"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--official-tree", required=True)
    ap.add_argument("--tests-dir", required=True)
    ap.add_argument("--subjects-md", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    tree = json.load(open(a.official_tree))
    if tree.get("truncated"):
        sys.exit("official tree is truncated; refusing to inventory")
    oblobs = {e["path"]: e["sha"] for e in tree["tree"] if e["type"] == "blob"}

    # Verify every official Markdown file we read against its pinned blob SHA.
    otext = {}
    for p, sha in oblobs.items():
        if not p.endswith(".md"):
            continue
        data = open(os.path.join(a.subjects_md, p), "rb").read()
        if git_blob_sha(data) != sha:
            sys.exit(f"blob mismatch for subjects/{p}")
        otext[p] = data

    roots = sorted({os.path.dirname(p) for p in oblobs
                    if p.endswith("/README.md") and "/audit/" not in "/" + p})
    containers = sorted({p.split("/")[0] for p in oblobs if "/" in p} - {r.split("/")[0] for r in roots if "/" not in r})

    # Local curriculum at HEAD.
    head = subprocess.check_output(["git", "-C", REPO, "rev-parse", "HEAD"], text=True).strip()
    # -z: NUL-separated, unquoted paths (non-ASCII names such as subjects/何 are
    # otherwise C-quoted by git and silently missed).
    ls = subprocess.check_output(["git", "-C", REPO, "ls-tree", "-r", "-z", "HEAD", "curriculum"], text=True)
    lblob_paths = collections.defaultdict(list)
    seg_dirs = collections.defaultdict(set)
    local_readmes = {}
    for line in ls.split("\0"):
        if not line:
            continue
        meta, path = line.split("\t", 1)
        _, typ, sha = meta.split()
        if typ != "blob":
            continue
        lblob_paths[sha].append(path)
        parts = path.split("/")[:-1]
        for i, seg in enumerate(parts):
            seg_dirs[seg].add("/".join(parts[: i + 1]))
        if path.endswith("README.md") and "/audit/" not in path:
            local_readmes[path] = open(os.path.join(REPO, path), "rb").read()
    local_norm = {p: norm(b) for p, b in local_readmes.items()}

    js = test_names(os.path.join(a.tests_dir, "tree-js.json"), r"(_test)?\.(json|js|mjs)$")
    dom = test_names(os.path.join(a.tests_dir, "tree-dom.json"), r"_test\.js$")
    sh = test_names(os.path.join(a.tests_dir, "tree-sh.json"), r"(_test)?\.sh$")

    def group(root, text, has_audit):
        top = root.split("/")[0]
        slug = root.split("/")[-1]
        if top == "java":
            return "java-" + (root.split("/")[1] if "/" in root else "root")
        if top in ("devops", "AI.GO", "cybersecurity", "gaming", "ai", "mobile-dev", "user-experience"):
            return top + ("-project" if has_audit else "-subject")
        if has_audit:
            return "track-project"
        if slug in dom or slug in js:
            return "js-exercise"
        if slug in sh:
            return "shell-exercise"
        if re.search(rb"```rust|cargo (run|test)|fn main", text):
            return "rust-exercise"
        if re.search(rb"```go|(^|\s)go run|package main", text):
            return "go-exercise"
        if re.search(rb"```(js|javascript)|devdocs\.io/javascript", text, re.I):
            return "js-exercise"
        return "unresolved"

    subjects = []
    for r in roots:
        slug = r.split("/")[-1]
        nested = [n for n in roots if n.startswith(r + "/")]
        own = [p for p in oblobs if p.startswith(r + "/") and not any(p.startswith(n + "/") for n in nested)]
        has_audit = any("/audit/" in "/" + p[len(r):] for p in own)
        text = otext.get(r + "/README.md", b"")
        on = norm(text)
        # Degenerate official READMEs (< 32 bytes, e.g. the 1-byte subjects/argsort) prefix-match
        # almost any file; treat them as stubs rather than claiming a content match.
        prefix = sorted(p for p, b in local_readmes.items()
                        if len(text) >= 32 and b.startswith(text))
        contained = [] if prefix else sorted(p for p, b in local_norm.items() if len(on) > 80 and on in b)
        # A shared image alone does not identify a subject (cybersecurity/image-inspector
        # shares one sample image with the different inspector-image subject).
        sha_hits = sorted({lp for p in own if not p.lower().endswith(IMAGE_EXT)
                           for lp in lblob_paths.get(oblobs[p], [])})
        names = sorted(seg_dirs.get(slug, []))
        if prefix:
            status = "present-exact"
        elif contained or sha_hits:
            status = "present-adapted"
        elif names:
            status = "name-collision"
        else:
            status = "absent"
        entry = {
            "official_path": "subjects/" + r,
            "readme_blob": oblobs.get(r + "/README.md"),
            "status": status,
            "local_paths": [os.path.dirname(p) for p in (prefix or contained)][:5]
            or sorted({os.path.dirname(p) for p in sha_hits})[:5],
        }
        if status in ("absent", "name-collision"):
            entry["candidate_group"] = group(r, text, has_audit)
            entry["has_official_audit"] = has_audit
            if names:
                entry["same_name_local_dirs"] = names[:5]
        subjects.append(entry)

    counts = collections.Counter(s["status"] for s in subjects)
    groups = collections.Counter(s["candidate_group"] for s in subjects if "candidate_group" in s)
    out = {
        "schema": 1,
        "generated_by": "scripts/inventory_official_catalog.py",
        "official": {"repo": "01-edu/public", "commit": OFFICIAL_COMMIT, "subjects_tree": SUBJECTS_TREE,
                     "markdown_files_hash_verified": len(otext)},
        "local": {"repo": "Vict1111-code/learning-platform", "commit": head},
        "method": __doc__.split("Inputs")[0].strip(),
        "counts": {"official_subject_roots": len(roots), "container_dirs_without_readme": containers,
                   "by_status": dict(counts), "review_queue_by_candidate_group": dict(groups.most_common())},
        "subjects": subjects,
    }
    with open(a.out, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(json.dumps(out["counts"], indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
