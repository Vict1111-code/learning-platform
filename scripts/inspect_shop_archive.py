#!/usr/bin/env python3
"""Inspect a large source ZIP as inert data, with disk-streamed bounded I/O.

This verifier NEVER extracts, imports, builds or runs archive contents.
It records the compressed SHA-256, central-directory metadata and optional CRC
stream validation only when safe limits permit.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import tempfile
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import zipfile

SHOP_URL = "https://assets.01-edu.org/shop/shop.zip"


def scan_zip(path: Path, expanded_limit: int = 900 * 1024 * 1024,
             max_entries: int = 50000) -> dict:
    with zipfile.ZipFile(path) as z:
        members = z.infolist()
        total = sum(x.file_size for x in members)
        unsafe = []
        encrypted = []
        for x in members:
            name = x.filename
            p = PurePosixPath(name)
            unix_mode = (x.external_attr >> 16) & 0o170000
            if name.startswith("/") or "\\" in name or ".." in p.parts or unix_mode == 0o120000:
                unsafe.append(name)
            if x.flag_bits & 1:
                encrypted.append(name)
        safe_for_crc = (not unsafe and not encrypted and
                        total <= expanded_limit and len(members) <= max_entries)
        failure = None
        if safe_for_crc:
            # z.testzip() reads/decompresses each member into bounded chunks,
            # without writing extracted files or executing code.
            failure = z.testzip()
        return {
            "zip_central_directory_valid": True,
            "zip_crc_valid": None if not safe_for_crc else failure is None,
            "crc_skipped": not safe_for_crc,
            "first_crc_error": failure,
            "entries": len(members),
            "uncompressed_bytes": total,
            "unsafe_paths_or_symlinks": unsafe[:30],
            "encrypted_entries": encrypted[:30],
            "sample_filenames": [x.filename for x in members[:60]],
            "rails_app_files_present": {
                "gemfile": any(x.filename.endswith("/Gemfile") for x in members),
                "config_routes": any(x.filename.endswith("/config/routes.rb") for x in members),
                "products_helper": any(x.filename.endswith("/app/helpers/products_helper.rb") for x in members),
                "registrations_controller": any(x.filename.endswith("/app/controllers/users/registrations_controller.rb")
                                               or x.filename.endswith("/app/controllers/registrations_controller.rb")
                                               for x in members),
            },
        }


def inspect_shop(url: str = SHOP_URL, max_bytes: int = 135 * 1024 * 1024,
                 timeout: float = 35.0, expanded_limit: int = 900 * 1024 * 1024) -> dict:
    if url != SHOP_URL:
        raise ValueError("Only the pinned original Shop URL is permitted")
    digest = hashlib.sha256()
    with tempfile.TemporaryDirectory(prefix="shop-original-zip-") as tmp:
        dest = Path(tmp) / "original-shop.zip"
        try:
            req = Request(url, headers={"User-Agent": "01edu-shop-archive-verifier/1.0"})
            with urlopen(req, timeout=timeout) as response:
                declared = response.headers.get("Content-Length")
                if declared and int(declared) > max_bytes:
                    return {"outcome": "too_large", "declared_bytes": int(declared)}
                amount = 0
                with dest.open("wb") as f:
                    while True:
                        chunk = response.read(min(1024 * 1024, max_bytes - amount + 1))
                        if not chunk:
                            break
                        amount += len(chunk)
                        if amount > max_bytes:
                            return {"outcome": "too_large", "cap_bytes": max_bytes}
                        digest.update(chunk)
                        f.write(chunk)
                report = {
                    "outcome": "downloaded",
                    "url": url, "downloaded_bytes": amount,
                    "sha256": digest.hexdigest(),
                    "content_type": response.headers.get("Content-Type"),
                    "final_url": response.url,
                    "no_extraction_or_execution": True,
                }
            try:
                report.update(scan_zip(dest, expanded_limit=expanded_limit))
            except (zipfile.BadZipFile, RuntimeError, OSError, ValueError, EOFError) as error:
                report["zip_central_directory_valid"] = False
                report["zip_error"] = str(error)[:240]
            return report
        except (HTTPError, URLError, TimeoutError, OSError, ValueError) as error:
            return {"outcome": "download_failed", "error": str(error)[:240]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--max-download-mb", type=int, default=135)
    parser.add_argument("--max-expanded-mb", type=int, default=900)
    parser.add_argument("--timeout", type=float, default=35)
    args = parser.parse_args()
    if not 120 <= args.max_download_mb <= 160:
        parser.error("Shop compressed archive cap must be between 120 and 160 MiB")
    data = inspect_shop(max_bytes=args.max_download_mb * 1024 * 1024,
                        expanded_limit=args.max_expanded_mb * 1024 * 1024,
                        timeout=args.timeout)
    print(json.dumps(data, indent=2))
    if args.output:
        args.output.write_text(json.dumps(data, indent=2) + "\n")
    return 0 if data.get("outcome") == "downloaded" and data.get("zip_central_directory_valid") else 1


if __name__ == "__main__":
    raise SystemExit(main())
