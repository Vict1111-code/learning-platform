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

from scripts import audit_full_stack_side_resources as audit

CONFIGURED_BASE = audit.BASE


class FullStackSideResourcesTests(unittest.TestCase):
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
                "# Official\n\n[Starter](https://assets.01-edu.org/shop/shop.zip)"
                + audit.BOUNDARY +
                "\n\n[Learn](https://example.org/guide)\n"
            )
            (directory / "README.md").write_text(
                "[SQL](https://assets.01-edu.org/mister-quiz/questions_and_answers.sql)"
            )

    def test_actual_track_directory(self):
        self.assertEqual(CONFIGURED_BASE, Path(audit.__file__).resolve().parents[1]
                         / "curriculum" / "08-Full-Stack-Side-Branch")

    def test_inventory_and_source_provenance(self):
        resources = audit.inventory()
        self.assertEqual(len(resources), 3)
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

    def test_localhost_is_not_an_external_http_failure(self):
        with patch.object(audit, "urlopen", side_effect=AssertionError("No local probe")):
            result = audit.probe("http://localhost/phpmyadmin/", 0.1)
        self.assertEqual(result["outcome"], "local_development_only")

    def test_seed_parser_no_execution(self):
        class Response:
            url = "https://example.org/questions.sql"
            headers = {"Content-Type": "text/plain"}
            def __enter__(self): return self
            def __exit__(self, *args): return None
            def read(self, *args):
                return b"CREATE TABLE questions (id INT);\nINSERT INTO questions VALUES (1);\n"
        with patch.object(audit, "urlopen", return_value=Response()):
            result = audit.inspect_sql_seed("https://example.org/questions.sql", 1, 1000)
        self.assertEqual(result["outcome"], "downloaded")
        self.assertTrue(result["contains_sql_insert"])
        self.assertTrue(result["contains_sql_create"])


if __name__ == "__main__":
    unittest.main()
