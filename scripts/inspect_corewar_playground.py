#!/usr/bin/env python3
"""Inspect the official Core War playground ZIP as inert data, never execute contents."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile

EXPECTED_GIT_SHA = "65d289b6497570705cad162fd236108b62f896b3"
MAX_ENTRIES = 3000
MAX_EXPANDED_BYTES = 100 * 1024 * 1024


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def verify(data: bytes, *, expected_sha: str = EXPECTED_GIT_SHA) -> dict:
    report = {
        "compressed_bytes": len(data),
        "git_blob_sha": blob_sha(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "source_hash_matches": blob_sha(data) == expected_sha,
        "zip_valid": False, "zip_crc_valid": False,
    }
    if not report["source_hash_matches"]:
        return report
    try:
        from io import BytesIO
        with zipfile.ZipFile(BytesIO(data)) as archive:
            entries = archive.infolist()
            total = sum(x.file_size for x in entries)
            unsafe = []
            for item in entries:
                name = item.filename
                mode = (item.external_attr >> 16) & 0o170000
                if (name.startswith("/") or "\\" in name
                        or ".." in PurePosixPath(name).parts or mode == 0o120000):
                    unsafe.append(name)
            report.update({
                "zip_valid": True,
                "entries": len(entries),
                "total_uncompressed_bytes": total,
                "unsafe_paths_or_symlinks": unsafe,
                "sample_filenames": [x.filename for x in entries[:75]],
            })
            if len(entries) > MAX_ENTRIES or total > MAX_EXPANDED_BYTES or unsafe:
                report["crc_skipped_due_to_limits"] = True
                return report
            report["zip_crc_valid"] = archive.testzip() is None
    except (zipfile.BadZipFile, OSError, RuntimeError, ValueError, EOFError) as exc:
        report["zip_error"] = str(exc)[:180]
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?", default=Path(
        "curriculum/07-Architecture-Outer-Branch/corewar/data/playground.zip"))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = verify(args.file.read_bytes())
    output = json.dumps(report, indent=2)
    print(output)
    if args.output:
        args.output.write_text(output + "\n", encoding="utf-8")
    return 0 if (report.get("source_hash_matches")
                 and report.get("zip_valid")
                 and report.get("zip_crc_valid")
                 and not report.get("unsafe_paths_or_symlinks")) else 1


if __name__ == "__main__":
    raise SystemExit(main())
