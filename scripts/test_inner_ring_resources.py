#!/usr/bin/env python3
"""Offline regression tests for Inner Ring external URL and safe ZIP inspection."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import zipfile

from scripts import audit_inner_ring_resources as audit

CONFIGURED_BASE = audit.BASE


class InnerRingResourceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        override = patch.object(audit, "BASE", self.root)
        override.start()
        self.addCleanup(override.stop)
        for subject in audit.SUBJECTS:
            folder = self.root / subject / "audit"
            folder.mkdir(parents=True)
            (folder.parent / "README.md").write_text(
                "# Official\n\n[Tester](https://assets.01-edu.org/atm-system/atm-system.zip)"
                + audit.BOUNDARY
                + "\n\n[Docs](https://example.org/inner_ring-guide)\n"
            )
            (folder / "README.md").write_text(
                "[Audit](https://assets.01-edu.org/atm-system/atm-system.zip)"
            )

    def test_live_configuration_points_at_inner_ring(self):
        self.assertEqual(
            CONFIGURED_BASE,
            Path(audit.__file__).resolve().parents[1] / "curriculum" / "06-Inner-Ring-Imperative-Algorithm"
        )

    def test_deduplicated_provenance_and_starter(self):
        resources = audit.inventory()
        self.assertEqual(len(resources), 2)
        original = [item for item in resources if item["starter_archive"]]
        self.assertEqual(len(original), 1)
        self.assertTrue(all(len(x["original_subjects"]) == 5 for x in original))
        self.assertEqual(len([x for x in resources if x["editorial_subjects"]]), 1)

    def test_markdown_url_suffix_cleanup(self):
        self.assertEqual(audit.normalize("https://example.org/stats)/"),
                         "https://example.org/stats")
        self.assertEqual(audit.normalize("https://example.org/docs`"),
                         "https://example.org/docs")

    def test_bare_query_marker_removed(self):
        self.assertEqual(audit.normalize("https://github.com/jroimartin/gocui?"),
                         "https://github.com/jroimartin/gocui")

    def test_http_416_retries_with_get(self):
        from urllib.error import HTTPError
        from unittest.mock import patch

        class Response:
            status = 206
            url = "https://example.org/test"
            headers = {"Content-Type": "text/html"}
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return None
            def read(self, *args):
                raise AssertionError("URL check must not download a body")

        requests = []
        def fake_urlopen(request, timeout):
            requests.append(request.get_method())
            if request.get_method() == "HEAD":
                raise HTTPError(request.full_url, 416, "range invalid", {}, None)
            return Response()

        with patch.object(audit, "urlopen", side_effect=fake_urlopen):
            result = audit.probe("https://example.org/test", timeout=0.1)
        self.assertEqual(result["status"], 206)
        self.assertEqual(requests, ["HEAD", "GET"])

    def test_inspect_zip_without_extraction(self):
        target = BytesIO()
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("README.md", "# Tester metadata")
            z.writestr("src/main.c", "not executed")
        inspected = audit.inspect_zip(target.getvalue())
        self.assertTrue(inspected["zip_valid"])
        self.assertEqual(inspected["entries"], 2)
        self.assertEqual(inspected["unsafe_paths_or_symlinks"], [])
        self.assertFalse(inspected["content_validation_skipped"])

    def test_bad_zip_rejected(self):
        self.assertFalse(audit.inspect_zip(b"invalid")["zip_valid"])

    def test_traversal_zip_flagged(self):
        target = BytesIO()
        with zipfile.ZipFile(target, "w") as z:
            z.writestr("../unsafe-file", "unsafe")
        inspected = audit.inspect_zip(target.getvalue())
        self.assertIn("../unsafe-file", inspected["unsafe_paths_or_symlinks"])


if __name__ == "__main__":
    unittest.main()
