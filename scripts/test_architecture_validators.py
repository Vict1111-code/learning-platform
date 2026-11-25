#!/usr/bin/env python3
"""Regression tests for Architecture's offline structural and URL validators.

Run: python3 -m unittest scripts/test_architecture_validators.py -v
"""
from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

try:
    from scripts import validate_architecture_structure as structure
    from scripts import audit_architecture_links as resources
except ModuleNotFoundError:
    import validate_architecture_structure as structure
    import audit_architecture_links as resources


class ArchitectureGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name) / "curriculum" / "02-Architecture-Rust"
        self.base.mkdir(parents=True)
        structure_patch = patch.object(structure, "BASE", self.base)
        resource_patch = patch.object(resources, "BASE", self.base)
        structure_patch.start()
        resource_patch.start()
        self.addCleanup(structure_patch.stop)
        self.addCleanup(resource_patch.stop)
        self.manifest = {"subjects": {name: {} for name in structure.SUBJECTS},
                         "assets": {"rt/raytrace.png": "test-sha"}}
        for name in structure.SUBJECTS:
            folder = self.base / name
            (folder / "audit").mkdir(parents=True)
            (folder / "audit" / "README.md").write_text("# Historical audit\n")
            (folder / "README.md").write_text(
                "# Original subject\n\n" + structure.GUIDE_MARKER +
                "\n\n" + "\n\n".join("### " + heading + "\n\nContent"
                                        for heading in structure.REQUIRED) +
                "\n\n[Audit](./audit/README.md)\n")
        (self.base / "rt" / "raytrace.png").write_bytes(b"synthetic-fixture")
        for name in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "VALIDATION.md"):
            (self.base / name).write_text("# " + name + "\n\n"
                                          "[First](./0-shell/README.md)\n")
        (self.base / "SOURCE-MANIFEST.json").write_text(json.dumps(self.manifest))

    def run_gate(self):
        with redirect_stdout(StringIO()) as output:
            result = structure.main()
        return result, output.getvalue()

    def test_clean_eight_subject_roster(self):
        result, log = self.run_gate()
        self.assertEqual(result, 0, log)
        self.assertIn("0 errors", log)

    def test_broken_editorial_link_fails(self):
        file = self.base / "rt" / "README.md"
        file.write_text(file.read_text() + "\n[Missing](./not-here.png)\n")
        result, log = self.run_gate()
        self.assertEqual(result, 1)
        self.assertIn("not-here.png", log)

    def test_broken_original_link_warns_but_preserves_source(self):
        file = self.base / "filler" / "README.md"
        original = file.read_text()
        file.write_text(original.replace("# Original subject",
                                         "# Original subject\n\n[Old](../missing.md)"))
        result, log = self.run_gate()
        self.assertEqual(result, 0, log)
        self.assertIn("WARN:", log)
        self.assertIn("missing.md", log)

    def test_source_asset_missing_is_error(self):
        (self.base / "rt" / "raytrace.png").unlink()
        result, log = self.run_gate()
        self.assertEqual(result, 1)
        self.assertIn("missing official asset", log)

    def test_missing_guide_section_is_error(self):
        file = self.base / "smart-road" / "README.md"
        file.write_text(file.read_text().replace("### Learning Resources",
                                                "### Resources"))
        result, log = self.run_gate()
        self.assertEqual(result, 1)
        self.assertIn("missing guide section Learning Resources", log)

    def test_code_fence_example_does_not_create_link(self):
        file = self.base / "rt" / "README.md"
        file.write_text(file.read_text() +
                        "\n\n```md\n[Not a real link](./does-not-exist.md)\n```\n")
        result, log = self.run_gate()
        self.assertEqual(result, 0, log)

    def test_duplicate_guide_boundary_is_error(self):
        file = self.base / "rt" / "README.md"
        file.write_text(file.read_text() + structure.GUIDE_MARKER)
        result, log = self.run_gate()
        self.assertEqual(result, 1)
        self.assertIn("one separately marked", log)

    def test_external_resource_inventory_deduplicates(self):
        file = self.base / "rt" / "README.md"
        file.write_text(file.read_text() +
                        "\n[Example](https://example.org/tutorial)\n" +
                        "\n[Repeat](https://example.org/tutorial)\n")
        items = resources.inventory()
        matches = [item for item in items if item["url"] == "https://example.org/tutorial"]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["editorial_subjects"], ["rt"])

    def test_url_normalization_with_parentheses(self):
        self.assertEqual(
            resources.normalize_url("https://en.wikipedia.org/wiki/Ray_tracing_(graphics))"),
            "https://en.wikipedia.org/wiki/Ray_tracing_(graphics)"
        )


if __name__ == "__main__":
    unittest.main()
