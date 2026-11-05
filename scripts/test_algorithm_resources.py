#!/usr/bin/env python3
"""Offline regression tests for Algorithm external URL and safe ZIP inspection."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import zipfile

from scripts import audit_algorithm_resources as audit

CONFIGURED_BASE = audit.BASE


class AlgorithmResourceTests(unittest.TestCase):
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
                "# Official\n\n[Tester](https://assets.01-edu.org/guess-it/guess-it-dockerized.zip)"
                + audit.BOUNDARY
                + "\n\n[Docs](https://example.org/algorithm-guide)\n"
            )
            (folder / "README.md").write_text(
                "[Audit](https://assets.01-edu.org/stats-projects/stat-bin-dockerized.zip)"
            )

    def test_live_configuration_points_at_algorithm(self):
        self.assertEqual(
            CONFIGURED_BASE,
            Path(audit.__file__).resolve().parents[1] / "curriculum" / "04-Algorithm"
        )

    def test_deduplicated_provenance_and_testers(self):
        resources = audit.inventory()
        self.assertEqual(len(resources), 3)
        original = [item for item in resources if item["tester_archive"]]
        self.assertEqual(len(original), 2)
        self.assertTrue(all(len(x["original_subjects"]) == 4 for x in original))
        self.assertEqual(len([x for x in resources if x["editorial_subjects"]]), 1)

    def test_markdown_url_suffix_cleanup(self):
        self.assertEqual(audit.normalize("https://example.org/stats)/"),
                         "https://example.org/stats")
        self.assertEqual(audit.normalize("https://example.org/docs`"),
                         "https://example.org/docs")

    def test_inspect_zip_without_extraction(self):
        target = BytesIO()
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("README.md", "# Tester metadata")
            z.writestr("bin/math-skills", "not executed")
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
