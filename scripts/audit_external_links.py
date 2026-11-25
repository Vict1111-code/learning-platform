#!/usr/bin/env python3
"""Inventory and live-check every external http(s) link in curriculum Markdown.

Usage:
  python3 scripts/audit_external_links.py                       # offline inventory summary
  python3 scripts/audit_external_links.py --check --output R.json

Each URL is tagged with where it occurs: `original` (inside bytes that hash to a pinned
official file, per OFFICIAL-FILE-MANIFEST-cf255dd8.json; never edited) or `editorial` (inside a reconstruction guide or a repository document,
which can be fixed). --check sends HEAD (falling back to GET) with bounded per-host
concurrency and records status, redirects and errors. Report only: third-party outages
and bot blocking (403/429) are not curriculum errors, so this never fails CI.
"""
import argparse
import collections
import hashlib
import json
import pathlib
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = pathlib.Path(__file__).resolve().parents[1]
CUR = ROOT / "curriculum"
URL = re.compile(r"https?://[^\s\"'<>`\]]+")
UA = "Mozilla/5.0 (compatible; curriculum-link-audit/1.0)"


def blob(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def official_prefix_length(data, shas, sizes):
    """Length of the leading bytes that are an official file, or 0."""
    for size in sizes:
        if size <= len(data) and blob(data[:size]) in shas:
            return size
    return 0


def _trim(u):
    u = u.rstrip()
    # strip trailing markdown emphasis / punctuation that is not part of the URL
    while u and u[-1] in "_*.,;:!\u2019'\"":
        u = u[:-1]
    # a trailing ")" only belongs to the URL if the path itself opened a "("
    while u.endswith(")") and u.count(")") > u.count("("):
        u = u[:-1]
    return u


def classify_url(u):
    """Expected-failure classes that are not repository defects."""
    if "Vict1111-code/learning-platform" in u or u.rstrip("/") == "https://github.com/Vict1111-code":
        return "expected-private-repo"
    if "YOUR-USERNAME" in u or "your-username" in u or "<" in u or "example.com" in u:
        return "expected-placeholder"
    return None


def inventory():
    manifest = json.loads((CUR / "OFFICIAL-FILE-MANIFEST-cf255dd8.json").read_text(encoding="utf-8"))["files"]
    shas = {sha for sha, _ in manifest.values()}
    sizes = sorted({size for p, (_, size) in manifest.items() if p.endswith(".md")}, reverse=True)
    urls = collections.defaultdict(lambda: {"original": set(), "editorial": set()})
    for md in sorted(CUR.rglob("*.md")):
        rel = md.relative_to(ROOT).as_posix()
        data = md.read_bytes()
        cut = official_prefix_length(data, shas, sizes)
        # Character offset of the official prefix (decode the prefix alone).
        cut = len(data[:cut].decode("utf-8", errors="replace"))
        text = data.decode("utf-8", errors="replace")
        for m in URL.finditer(text):
            u = _trim(m.group(0))
            urls[u]["original" if m.start() < cut else "editorial"].add(rel)
    return urls


def check(url, timeout=20):
    for method in ("HEAD", "GET"):
        try:
            req = Request(url, method=method, headers={"User-Agent": UA, "Accept": "*/*"})
            with urlopen(req, timeout=timeout) as r:
                return {"status": r.status, "final_url": r.geturl() if r.geturl() != url else None}
        except HTTPError as e:
            if method == "HEAD" and e.code in (403, 404, 405, 429, 501):
                continue
            return {"status": e.code}
        except (URLError, TimeoutError, OSError, ValueError) as e:
            if method == "HEAD":
                continue
            return {"status": None, "error": type(getattr(e, "reason", e)).__name__ + ": " + str(getattr(e, "reason", e))[:120]}
    return {"status": None, "error": "unreachable"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--output")
    ap.add_argument("--per-host", type=int, default=3)
    a = ap.parse_args()
    urls = inventory()
    hosts = collections.Counter(re.sub(r"https?://([^/]+).*", r"\1", u) for u in urls)
    summary = {"distinct_urls": len(urls), "distinct_hosts": len(hosts),
               "in_original_text": sum(bool(v["original"]) for v in urls.values()),
               "in_editorial_text": sum(bool(v["editorial"]) for v in urls.values())}
    print(json.dumps(summary))
    if not a.check:
        return 0
    sems = collections.defaultdict(lambda: threading.Semaphore(a.per_host))
    results = {}

    def run(u):
        host = re.sub(r"https?://([^/]+).*", r"\1", u)
        with sems[host]:
            results[u] = check(u)
            time.sleep(0.2)

    with ThreadPoolExecutor(48) as ex:
        list(ex.map(run, sorted(urls)))

    def bucket_for(u, r):
        c = classify_url(u)
        if c:
            return c
        return bucket(r)

    def bucket(r):
        s = r.get("status")
        if s is not None and 200 <= s < 400:
            return "ok"
        if s in (401, 403, 429, 999):
            return "blocked-or-auth"
        if s in (404, 410):
            return "not-found"
        if s is None:
            return "unreachable"
        return "other-http-error"

    counts = collections.Counter(bucket_for(u, r) for u, r in results.items())
    problems = []
    for u in sorted(results):
        r = results[u]
        b = bucket_for(u, r)
        if b in ("ok", "expected-private-repo", "expected-placeholder"):
            continue
        problems.append({"url": u, "result": b, **r,
                         "original_sources": sorted(urls[u]["original"])[:5],
                         "editorial_sources": sorted(urls[u]["editorial"])[:5]})
    report = {"checked_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "note": "Report only. 'blocked-or-auth' usually means the site refuses automated clients, not that the page is gone. Original-text links are never edited; editorial ones can be fixed.",
              "summary": summary, "results": dict(counts),
              "problems_in_editorial_text": sum(bool(p["editorial_sources"]) for p in problems if p["result"] in ("not-found", "unreachable", "other-http-error")),
              "problems": problems}
    print(json.dumps({"results": dict(counts), "problems_in_editorial_text": report["problems_in_editorial_text"]}))
    if a.output:
        pathlib.Path(a.output).write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
