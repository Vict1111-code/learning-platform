#!/usr/bin/env python3
"""Offline tests for the read-only AdminSys external resource auditor."""
from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from scripts import audit_adminsys_resources as audit

CONFIGURED_BASE = audit.BASE


class ResourceAuditTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "05-AdminSys"
        self.root.mkdir()
        p = patch.object(audit, "BASE", self.root)
        p.start()
        self.addCleanup(p.stop)
        for subject in audit.SUBJECTS:
            directory = self.root / subject
            (directory / "audit").mkdir(parents=True)
            (directory / "README.md").write_text(
                "# Original\n[Image](https://assets.01-edu.org/sys/01_add-vm.tar.gz)"
                + audit.BOUNDARY
                + "\n[Reference](https://example.org/reference)\n"
            )
            (directory / "audit" / "README.md").write_text(
                "[VM](https://assets.01-edu.org/sys/01_add_vm.utm.zip)\n"
            )

    def test_configured_directory_correct(self):
        self.assertEqual(
            CONFIGURED_BASE,
            Path(audit.__file__).resolve().parents[1] / "curriculum" / "05-AdminSys"
        )

    def test_inventory_provenance_and_deduplication(self):
        entries = audit.inventory()
        self.assertEqual(len(entries), 3)
        self.assertEqual(sum(x["kind"] == "vm_archive" for x in entries), 2)
        self.assertTrue(all(len(x["original_subjects"]) == 6 for x in entries
                            if x["url"].endswith("tar.gz")))
        self.assertTrue(all(len(x["audit_subjects"]) == 6 for x in entries
                            if x["url"].endswith("utm.zip")))
        self.assertEqual(len([x for x in entries if x["editorial_subjects"]]), 1)

    def test_url_normalization(self):
        self.assertEqual(audit.normalize("https://example.org/docs)/"),
                         "https://example.org/docs")
        self.assertEqual(audit.normalize("https://example.org/docs`"),
                         "https://example.org/docs")

    def test_non_archive_asset_index(self):
        self.assertFalse(bool(audit.VM_ARCHIVE.fullmatch(
            "https://assets.01-edu.org/sys")))
        self.assertTrue(bool(audit.VM_ARCHIVE.fullmatch(
            "https://assets.01-edu.org/sys/01_scan_laptop.utm.zip")))

    def test_http_error_metadata_without_fallback_for_404(self):
        def fake_open(request, timeout):
            raise HTTPError(request.full_url, 404, "missing", {}, None)
        with patch.object(audit, "urlopen", side_effect=fake_open) as mocked:
            result = audit.probe("https://example.org/not-found", 0.1)
        self.assertEqual(result["status"], 404)
        self.assertEqual(mocked.call_count, 1)

    def test_fallback_range_get_never_downloads_body(self):
        class FakeResponse:
            status = 206
            url = "https://example.org/asset.tar.gz"
            headers = {"Content-Type": "application/gzip", "Content-Range": "bytes 0-0/500"}
            def __enter__(self): return self
            def __exit__(self, *args): return None
            def read(self, *args): raise AssertionError("VM body must not be read")
        methods = []
        def fake_open(request, timeout):
            methods.append((request.get_method(), request.headers.get("Range")))
            if request.get_method() == "HEAD":
                raise HTTPError(request.full_url, 405, "no HEAD", {}, None)
            return FakeResponse()
        with patch.object(audit, "urlopen", side_effect=fake_open):
            result = audit.probe("https://example.org/asset.tar.gz", 0.1)
        self.assertEqual(result["status"], 206)
        self.assertEqual([m[0] for m in methods], ["HEAD", "GET"])
        self.assertEqual(methods[-1][1], "bytes=0-0")


if __name__ == "__main__":
    unittest.main()
