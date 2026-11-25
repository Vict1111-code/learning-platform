#!/usr/bin/env python3
"""Repository-wide check of relative links and image references in curriculum Markdown.

Scans every .md file under curriculum/ (all Piscines and tracks), outside fenced and
inline code, for Markdown links/images `[..](target)` / `![..](target)`, reference
definitions `[id]: target`, and HTML `src=`/`href=` attributes. External (scheme://),
mailto:, and pure #anchor targets are skipped. Each relative target (query, fragment
removed, percent-decoded) must exist on disk.

Broken links inside preserved ORIGINAL official text cannot be fixed without changing
the original bytes, so they are recorded in curriculum/KNOWN-RELATIVE-LINK-GAPS.json
with a reason. Anything else broken fails. Stale gap entries also fail.
"""
import json
import pathlib
import re
import sys
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parents[1]
CUR = ROOT / "curriculum"
GAPS = CUR / "KNOWN-RELATIVE-LINK-GAPS.json"

FENCE = re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.M | re.S)
INLINE = re.compile(r"`[^`\n]*`")
MD_LINK = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
REF_DEF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?([^\s<>]+)>?(?:\s|$)", re.M)
HTML_ATTR = re.compile(r"""\b(?:src|href)\s*=\s*["']([^"']+)["']""", re.I)
SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", re.I)


def targets(text):
    text = INLINE.sub("", FENCE.sub("", text))
    for rx in (MD_LINK, REF_DEF, HTML_ATTR):
        for m in rx.finditer(text):
            yield m.group(1)


def scan():
    broken = []
    for md in sorted(CUR.rglob("*.md")):
        text = md.read_text(encoding="utf-8", errors="replace")
        for t in targets(text):
            if SKIP.match(t) or "{{" in t:
                continue
            path = unquote(t.split("#", 1)[0].split("?", 1)[0])
            if not path:
                continue
            base = ROOT if path.startswith("/") else md.parent
            if not (base / path.lstrip("/")).exists():
                broken.append({"source": md.relative_to(ROOT).as_posix(), "target": t})
    return broken


def main() -> int:
    broken = scan()
    if "--list" in sys.argv:
        json.dump(broken, sys.stdout, indent=1, ensure_ascii=False)
        return 0
    gaps = json.loads(GAPS.read_text(encoding="utf-8"))["gaps"] if GAPS.is_file() else []
    known = {(g["source"], g["target"]) for g in gaps}
    found = {(b["source"], b["target"]) for b in broken}
    errors = [f"broken: {s} -> {t}" for s, t in sorted(found - known)]
    errors += [f"stale gap entry (now resolves or text changed): {s} -> {t}" for s, t in sorted(known - found)]
    for e in errors:
        print("ERROR:", e)
    print(f"Relative links: {len(found)} broken targets, {len(found & known)} recorded upstream gaps, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
