#!/usr/bin/env python3
"""Inventory Architecture Outer Branch resource URLs; optionally inspect live HTTP and starter ZIPs.

No archive is extracted, imported or executed. Failed external requests are
reported as evidence, not treated as failures of source-integrity CI.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urlsplit
import zipfile

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "07-Architecture-Outer-Branch"
SUBJECTS = ("corewar", "system-monitor", "wget", "zappy")
BOUNDARY = "\n---\n\n## Reconstruction learning guide"
URL = re.compile(r"https?://[^\s<>\"']+")
FENCE = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")
STARTERS = {"https://assets.01-edu.org/system-monitor/system-monitor.zip"}
SQL_SEED = None


def normalize(raw: str) -> str:
    url = raw.rstrip(".,;:`?")
    while url.endswith(")/") and url.count(")") > url.count("("):
        url = url[:-2]
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1]
    return url.rstrip("]`?")


def inventory() -> list[dict]:
    result: dict[str, dict] = {}
    for subject in SUBJECTS:
        file = BASE / subject / "README.md"
        parts = file.read_text(encoding="utf-8").split(BOUNDARY, 1)
        for i, part in enumerate(parts):
            for match in URL.finditer(FENCE.sub("", part)):
                url = normalize(match.group())
                entry = result.setdefault(url, {
                    "url": url, "original_subjects": [], "editorial_subjects": [],
                    "starter_archive": url in STARTERS,
                })
                key = "original_subjects" if i == 0 else "editorial_subjects"
                if subject not in entry[key]:
                    entry[key].append(subject)
        audit = BASE / subject / "audit" / "README.md"
        for match in URL.finditer(FENCE.sub("", audit.read_text(encoding="utf-8"))):
            url = normalize(match.group())
            entry = result.setdefault(url, {
                "url": url, "original_subjects": [], "editorial_subjects": [],
                "starter_archive": url in STARTERS,
            })
            if subject not in entry["original_subjects"]:
                entry["original_subjects"].append(subject)
    return sorted(result.values(), key=lambda item: item["url"])


def probe(url: str, timeout: float) -> dict:
    hostname = (urlsplit(url).hostname or "").lower()
    if hostname in {"link_of_your_choice.com", "some_url.ogr"} or hostname.endswith(".example"):
        return {"outcome": "example_only", "status": None,
                "reason": "placeholder in preserved original instructions, not an actual web resource"}
    if hostname in ("localhost", "127.0.0.1", "::1") or hostname.endswith(".localhost"):
        return {"outcome": "local_development_only", "status": None,
                "reason": "local service requires a user-configured development environment"}
    for method in ("HEAD", "GET"):
        try:
            request = Request(url, method=method, headers={
                "User-Agent": "01edu-architecture-outer-audit/1.0",
                "Accept": "*/*",
                "Range": "bytes=0-0" if method == "GET" else "",
            })
            with urlopen(request, timeout=timeout) as response:
                return {"outcome": "reachable", "status": response.status,
                        "method": method, "final_url": response.url,
                        "content_type": response.headers.get("Content-Type"),
                        "content_length": response.headers.get("Content-Length")}
        except HTTPError as error:
            if method == "HEAD" and error.code in (401, 403, 405, 416, 429, 501):
                continue
            if error.code in (401, 403, 429):
                return {"outcome": "access_restricted", "status": error.code,
                        "method": method, "final_url": error.url}
            return {"outcome": "http_error", "status": error.code,
                    "method": method, "final_url": error.url}
        except (TimeoutError, URLError, OSError) as error:
            if method == "HEAD":
                continue
            return {"outcome": "request_failed", "status": None,
                    "error": str(error)[:160]}
    return {"outcome": "request_failed", "status": None}


def inspect_zip(data: bytes) -> dict:
    try:
        with zipfile.ZipFile(BytesIO(data)) as z:
            info = z.infolist()
            unsafe = [x.filename for x in info if
                      x.filename.startswith("/") or
                      ".." in Path(x.filename).parts or
                      ((x.external_attr >> 16) & 0o170000) == 0o120000]
            total = sum(x.file_size for x in info)
            # Avoid decompressing an archive bomb during metadata inspection.
            too_large = total > 200 * 1024 * 1024 or len(info) > 10000
            return {"zip_valid": False if too_large else z.testzip() is None,
                    "content_validation_skipped": too_large,
                    "entries": len(info), "unsafe_paths_or_symlinks": unsafe[:20],
                    "total_uncompressed_bytes": total,
                    "sample_filenames": [x.filename for x in info[:35]]}
    except (zipfile.BadZipFile, RuntimeError, OSError, ValueError) as error:
        return {"zip_valid": False, "error": str(error)[:160]}


def inspect_starter(url: str, timeout: float, limit: int) -> dict:
    try:
        req = Request(url, headers={"User-Agent": "01edu-architecture-outer-audit/1.0"})
        with urlopen(req, timeout=timeout) as response:
            size = response.headers.get("Content-Length")
            if size and int(size) > limit:
                return {"outcome": "too_large", "declared_bytes": int(size)}
            data = response.read(limit + 1)
            if len(data) > limit:
                return {"outcome": "too_large", "limit_bytes": limit}
            result = {"outcome": "downloaded", "downloaded_bytes": len(data),
                      "sha256": hashlib.sha256(data).hexdigest(),
                      "final_url": response.url,
                      "content_type": response.headers.get("Content-Type")}
            result.update(inspect_zip(data))
            return result
    except (HTTPError, URLError, TimeoutError, OSError, ValueError) as error:
        return {"outcome": "download_failed", "error": str(error)[:160]}


def inspect_sql_seed(url: str, timeout: float, limit: int) -> dict:
    """Inspect SQL bytes as inert text: no database import or SQL execution."""
    try:
        request = Request(url, headers={"User-Agent": "01edu-architecture-outer-audit/1.0"})
        with urlopen(request, timeout=timeout) as response:
            declared = response.headers.get("Content-Length")
            if declared and int(declared) > limit:
                return {"outcome": "too_large", "declared_bytes": int(declared)}
            data = response.read(limit + 1)
            if len(data) > limit:
                return {"outcome": "too_large", "limit_bytes": limit}
            result = {"outcome": "downloaded", "downloaded_bytes": len(data),
                      "sha256": hashlib.sha256(data).hexdigest(),
                      "content_type": response.headers.get("Content-Type"),
                      "final_url": response.url}
            try:
                text = data.decode("utf-8-sig")
                result["utf8_valid"] = True
                result["line_count"] = len(text.splitlines())
                result["contains_sql_insert"] = bool(re.search(r"(?i)\bINSERT\s+INTO\b", text))
                result["contains_sql_create"] = bool(re.search(r"(?i)\bCREATE\s+TABLE\b", text))
            except UnicodeError:
                result["utf8_valid"] = False
            return result
    except (HTTPError, URLError, TimeoutError, OSError, ValueError) as error:
        return {"outcome": "download_failed", "error": str(error)[:160]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--inspect-starters", action="store_true")
    parser.add_argument("--timeout", type=float, default=8.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--max-zip-mb", type=int, default=40)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    entries = inventory()
    if args.check:
        with ThreadPoolExecutor(max_workers=max(1, min(12, args.workers))) as pool:
            tasks = {pool.submit(probe, item["url"], args.timeout): item for item in entries}
            for future in as_completed(tasks):
                tasks[future]["http"] = future.result()
    testers = {}
    if args.inspect_starters:
        with ThreadPoolExecutor(max_workers=3) as pool:
            tasks = {pool.submit(inspect_starter, url, args.timeout,
                                 args.max_zip_mb * 1024 * 1024): url for url in STARTERS}
            for future in as_completed(tasks):
                testers[tasks[future]] = future.result()
    seed = {}
    # No SQL seed belongs to this track; do not fetch an unrelated URL.
    report = {
        "track": "07-Architecture-Outer-Branch", "subject_count": len(SUBJECTS),
        "unique_url_count": len(entries), "live_checked": args.check,
        "zip_inspected": args.inspect_starters,
        "checked_at_utc": datetime.now(timezone.utc).isoformat() if
            (args.check or args.inspect_starters) else None,
        "resources": entries, "starter_archives": testers, 
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    counts = {}
    for item in entries:
        if args.check:
            key = item["http"]["outcome"]
            counts[key] = counts.get(key, 0) + 1
    print(json.dumps({"subjects": len(SUBJECTS), "unique_links": len(entries),
                      "outcomes": counts, "starters": testers, }, indent=2))
    if args.check:
        for item in entries:
            if item["http"]["outcome"] != "reachable":
                print("REVIEW:", item["url"], item["http"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
