#!/usr/bin/env python3
"""Non-executing tests for exact Core War playground ZIP verification."""
from __future__ import annotations

from io import BytesIO
import unittest
import zipfile

from scripts.inspect_corewar_playground import blob_sha, verify


def fixture(files: dict[str, bytes]) -> bytes:
    buffer = BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, value in files.items():
            archive.writestr(name, value)
    return buffer.getvalue()


class PlaygroundVerifierTests(unittest.TestCase):
    def test_valid_zip_integrity(self):
        data = fixture({"players_src/valid/example.s": b"source"})
        result = verify(data, expected_sha=blob_sha(data))
        self.assertTrue(result["zip_valid"])
        self.assertTrue(result["zip_crc_valid"])
        self.assertEqual(result["unsafe_paths_or_symlinks"], [])

    def test_wrong_original_sha_blocks_inspection(self):
        data = fixture({"test": b"data"})
        result = verify(data, expected_sha="0" * 40)
        self.assertFalse(result["source_hash_matches"])
        self.assertFalse(result["zip_valid"])

    def test_path_traversal_is_flagged(self):
        data = fixture({"../outside": b"unsafe"})
        result = verify(data, expected_sha=blob_sha(data))
        self.assertIn("../outside", result["unsafe_paths_or_symlinks"])
        self.assertFalse(result["zip_crc_valid"])

    def test_nonzip_is_rejected(self):
        data = b"not a zip"
        result = verify(data, expected_sha=blob_sha(data))
        self.assertFalse(result["zip_valid"])


if __name__ == "__main__":
    unittest.main()
