#!/usr/bin/env python3
"""Audit AdminSys external learning resources, WITHOUT downloading VM images.

Offline mode inventories original subject, audit, and editorial URLs.
--check performs bounded HEAD requests and small ranged GET fallbacks only.
No appliance disk images are fetched, extracted, booted or executed.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "05-AdminSys"
SUBJECTS = ("linux", "login", "add-vm", "connect", "remote", "scan")
BOUNDARY = "\n---\n\n## Reconstruction learning guide"
URL = re.compile(r"https?://[^\s<>\"']+")
FENCE = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")
VM_ARCHIVE = re.compile(r"^https://assets\.01-edu\.org/sys/[^/]+\.(?:tar\.gz|utm\.zip)$")


def normalize(raw: str) -> str:
    url = raw.rstrip(".,;:`")
    while url.endswith(")/") and url.count(")") > url.count("("):
        url = url[:-2]
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1]
    return url.rstrip("]`")


def inventory() -> list[dict]:
    entries: dict[str, dict] = {}
    def collect(section: str, subject: str, location: str) -> None:
        for match in URL.finditer(FENCE.sub("", section)):
            url = normalize(match.group())
            entry = entries.setdefault(url, {
                "url": url, "kind": "vm_archive" if VM_ARCHIVE.fullmatch(url)
                    else ("course_asset_index" if url.rstrip("/") ==
                          "https://assets.01-edu.org/sys" else "learning_resource"),
                "original_subjects": [], "editorial_subjects": [], "audit_subjects": [],
            })
            key = {"original": "original_subjects", "editorial": "editorial_subjects",
                   "audit": "audit_subjects"}[location]
            if subject not in entry[key]:
                entry[key].append(subject)
    for subject in SUBJECTS:
        parts = (BASE / subject / "README.md").read_text(encoding="utf-8").split(BOUNDARY, 1)
        collect(parts[0], subject, "original")
        if len(parts) == 2:
            collect(parts[1], subject, "editorial")
        collect((BASE / subject / "audit" / "README.md").read_text(encoding="utf-8"),
                subject, "audit")
    return sorted(entries.values(), key=lambda entry: entry["url"])


def probe(url: str, timeout: float) -> dict:
    # All requests are metadata-only. The GET fallback is a 0-0 byte range;
    # do not read response bodies even if the remote server ignores Range.
    for method in ("HEAD", "GET"):
        headers = {"User-Agent": "01edu-adminsys-curriculum-link-check/1.0",
                   "Accept": "*/*"}
        if method == "GET":
            headers["Range"] = "bytes=0-0"
        request = Request(url, method=method, headers=headers)
        try:
            with urlopen(request, timeout=timeout) as response:
                return {
                    "outcome": "reachable", "status": response.status,
                    "method": method, "final_url": response.url,
                    "content_type": response.headers.get("Content-Type"),
                    "content_length": response.headers.get("Content-Length"),
                    "content_range": response.headers.get("Content-Range"),
                    "last_modified": response.headers.get("Last-Modified"),
                    "etag": response.headers.get("ETag"),
                }
        except HTTPError as error:
            if method == "HEAD" and error.code in (403, 405, 501):
                continue
            return {"outcome": "http_error", "status": error.code,
                    "method": method, "final_url": error.url}
        except (TimeoutError, URLError, OSError) as error:
            if method == "HEAD":
                continue
            return {"outcome": "request_failed", "status": None,
                    "error": str(error)[:180]}
    return {"outcome": "request_failed", "status": None}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="bounded metadata-only HTTP checks")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--timeout", type=float, default=7.0)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    links = inventory()
    if args.check:
        with ThreadPoolExecutor(max_workers=max(1, min(args.workers, 12))) as pool:
            jobs = {pool.submit(probe, entry["url"], args.timeout): entry for entry in links}
            for job in as_completed(jobs):
                jobs[job]["http"] = job.result()
    counts: dict[str, int] = {}
    for entry in links:
        if args.check:
            outcome = entry["http"]["outcome"]
            counts[outcome] = counts.get(outcome, 0) + 1
    report = {
        "track": "05-AdminSys", "subject_count": len(SUBJECTS),
        "unique_url_count": len(links),
        "vm_archive_count": sum(entry["kind"] == "vm_archive" for entry in links),
        "network_check": args.check,
        "appliances_downloaded_or_executed": False,
        "checked_at_utc": datetime.now(timezone.utc).isoformat() if args.check else None,
        "counts": counts, "resources": links,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"subjects": len(SUBJECTS),
                      "unique_links": report["unique_url_count"],
                      "vm_archives": report["vm_archive_count"],
                      "outcomes": counts}, indent=2))
    if args.check:
        for entry in links:
            if entry["http"]["outcome"] != "reachable":
                print("REVIEW:", entry["url"], entry["http"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
