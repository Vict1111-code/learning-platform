#!/usr/bin/env python3
"""Offline synthetic tests for Full Stack Side Branch URL and inert archives."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.error import HTTPError
import unittest
import zipfile

from scripts import audit_architecture_outer_resources as audit

CONFIGURED_BASE = audit.BASE


class ArchitectureOuterResourcesTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        p = patch.object(audit, "BASE", self.root)
        p.start()
        self.addCleanup(p.stop)
        for subject in audit.SUBJECTS:
            directory = self.root / subject / "audit"
            directory.mkdir(parents=True)
            (directory.parent / "README.md").write_text(
                "# Official\n\n[Starter](https://assets.01-edu.org/system-monitor/system-monitor.zip)"
                + audit.BOUNDARY +
                "\n\n[Learn](https://example.org/guide)\n"
            )
            (directory / "README.md").write_text(
                "[SQL](https://assets.01-edu.org/system-monitor/system-monitor.zip)"
            )

    def test_actual_track_directory(self):
        self.assertEqual(CONFIGURED_BASE, Path(audit.__file__).resolve().parents[1]
                         / "curriculum" / "07-Architecture-Outer-Branch")

    def test_inventory_and_source_provenance(self):
        resources = audit.inventory()
        self.assertEqual(len(resources), 2)
        starters = [r for r in resources if r["starter_archive"]]
        self.assertEqual(len(starters), 1)
        self.assertEqual(starters[0]["original_subjects"], list(audit.SUBJECTS))
        self.assertEqual(len([r for r in resources if r["editorial_subjects"]]), 1)

    def test_normalize_markdown_suffixes(self):
        self.assertEqual(audit.normalize("https://example.org/a)/"), "https://example.org/a")
        self.assertEqual(audit.normalize("https://example.org/a?"), "https://example.org/a")

    def test_zip_structure_without_running_code(self):
        buf = BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("app/models/example.rb", "not executed")
        status = audit.inspect_zip(buf.getvalue())
        self.assertTrue(status["zip_valid"])
        self.assertEqual(status["entries"], 1)
        self.assertFalse(status["content_validation_skipped"])

    def test_corrupt_zip_rejected(self):
        self.assertFalse(audit.inspect_zip(b"no zip")["zip_valid"])

    def test_traversal_path_detected(self):
        buf = BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("../escape", "bad")
        self.assertIn("../escape", audit.inspect_zip(buf.getvalue())["unsafe_paths_or_symlinks"])

    def test_http_416_head_falls_back_to_get(self):
        class Response:
            status = 206
            url = "https://example.org/file.zip"
            headers = {"Content-Type": "application/zip"}
            def __enter__(self): return self
            def __exit__(self, *args): return None
            def read(self, *args): raise AssertionError("request body should not be read")
        requests = []
        def mock_open(request, timeout):
            requests.append(request.get_method())
            if request.get_method() == "HEAD":
                raise HTTPError(request.full_url, 416, "range not satisfiable", {}, None)
            return Response()
        with patch.object(audit, "urlopen", side_effect=mock_open):
            result = audit.probe("https://example.org/file.zip", .2)
        self.assertEqual(requests, ["HEAD", "GET"])
        self.assertEqual(result["outcome"], "reachable")

    def test_placeholder_domains_not_probed(self):
        with patch.object(audit, "urlopen", side_effect=AssertionError("Do not request placeholders")):
            result = audit.probe("https://some_url.ogr/file.zip", 1)
        self.assertEqual(result["outcome"], "example_only")

    def test_markdown_url_parenthesis_and_question_normalized(self):
        self.assertEqual(audit.normalize("https://public.01-edu.org/subjects/good-practices/README.md)?"),
                         "https://public.01-edu.org/subjects/good-practices/README.md")

    def test_quora_http_403_classified_as_access_restricted(self):
        with patch.object(audit, "urlopen", side_effect=HTTPError(
                "https://www.quora.com/example", 403, "Forbidden", {}, None)):
            result = audit.probe("https://www.quora.com/example", 1)
        self.assertEqual(result["outcome"], "access_restricted")

    def test_localhost_is_not_an_external_http_failure(self):
        with patch.object(audit, "urlopen", side_effect=AssertionError("No local probe")):
            result = audit.probe("http://localhost/phpmyadmin/", 0.1)
        self.assertEqual(result["outcome"], "local_development_only")



if __name__ == "__main__":
    unittest.main()
