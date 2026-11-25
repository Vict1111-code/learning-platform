#!/usr/bin/env python3
"""Offline regression tests for Full Stack source and structural validators.

Run with: python3 -m unittest scripts.test_full_stack_validators -v
All fixtures are synthetic; production source hashes are independently checked
by validate_full_stack_sources.py.
"""
from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import validate_full_stack_sources as sources
from scripts import validate_full_stack_structure as structure
from scripts import audit_full_stack_links as resources

ACTUAL_RESOURCE_ROOT = resources.BASE


class FullStackGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "curriculum" / "03-Full-Stack-JS"
        self.root.mkdir(parents=True)
        for module in (sources, structure, resources):
            override = patch.object(module, "BASE", self.root)
            override.start()
            self.addCleanup(override.stop)
        self.subjects = {
            "make-your-game", "make-your-game/different-maps",
            "make-your-game/history", "make-your-game/score-handling",
            "real-time-forum", "real-time-forum/typing-in-progress",
            "graphql", "social-network",
            "social-network/cross-platform-appimage",
            "mini-framework", "bomberman-dom"
        }
        self.original = b"# Original task\n"
        self.audit = b"# Original audit\n"
        self.manifest = {"subjects": {}, "assets": {}}
        for subject in sorted(self.subjects):
            folder = self.root / subject
            (folder / "audit").mkdir(parents=True)
            (folder / "README.md").write_bytes(
                self.original + sources.BOUNDARY +
                b"\n\n" + b"\n\n".join(
                    ("### " + heading + "\n\nExample").encode()
                    for heading in structure.HEADINGS
                ) + b"\n\n[Audit](./audit/README.md)\n"
            )
            (folder / "audit" / "README.md").write_bytes(self.audit)
            self.manifest["subjects"][subject] = {
                "readme": sources.blob_sha(self.original),
                "audit": sources.blob_sha(self.audit),
            }
        img = self.root / "make-your-game" / "resources" / "59fps.jpeg"
        img.parent.mkdir(parents=True)
        img.write_bytes(b"synthetic-image")
        self.manifest["assets"]["make-your-game/resources/59fps.jpeg"] = (
            sources.blob_sha(img.read_bytes())
        )
        for name in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "VALIDATION.md"):
            (self.root / name).write_text(
                "# " + name + "\n\n[Game](./make-your-game/README.md)\n"
            )
        self.save_manifest()

    def save_manifest(self):
        (self.root / "SOURCE-MANIFEST.json").write_text(
            json.dumps(self.manifest), encoding="utf-8"
        )

    def run_gate(self, module):
        output = StringIO()
        with redirect_stdout(output):
            result = module.main()
        return result, output.getvalue()

    def test_clean_subject_roster_and_integrity(self):
        for module in (sources, structure):
            with self.subTest(module=module.__name__):
                status, output = self.run_gate(module)
                self.assertEqual(status, 0, output)

    def test_url_auditor_reads_full_stack_subjects(self):
        self.assertEqual(ACTUAL_RESOURCE_ROOT, resources.ROOT / "curriculum" / "03-Full-Stack-JS")
        # BASE is patched to the same synthetic root as both validators.
        self.assertEqual(resources.BASE, self.root)
        file = self.root / "graphql" / "README.md"
        file.write_text(file.read_text() +
                        "\n[Guide](https://example.org/fullstack-resource)\n")
        entries = resources.inventory()
        matches = [item for item in entries
                   if item["url"] == "https://example.org/fullstack-resource"]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["editorial_subjects"], ["graphql"])

    def test_campus_placeholder_never_makes_network_request(self):
        self.assertEqual(
            resources.verify("https://((DOMAIN))/api/auth/signin", timeout=0.1)["outcome"],
            "platform_placeholder",
        )

    def test_normalize_markdown_inline_code_url(self):
        self.assertEqual(
            resources.normalize_url("https://example.org/docs/`"),
            "https://example.org/docs/",
        )

    def test_markdown_adjacent_slash_is_not_part_of_url(self):
        self.assertEqual(
            resources.normalize_url("https://developer.mozilla.org/en-US/docs/Web/CSS/transform)/"),
            "https://developer.mozilla.org/en-US/docs/Web/CSS/transform",
        )

    def test_manifest_substitution_same_count_fails_both_gates(self):
        # A total-count check alone would falsely accept one replaced subject.
        record = self.manifest["subjects"].pop("graphql")
        self.manifest["subjects"]["invented-subject"] = record
        self.save_manifest()
        for module in (sources, structure):
            with self.subTest(module=module.__name__):
                status, output = self.run_gate(module)
                self.assertEqual(status, 1, output)
                self.assertIn("subject roster", output)

    def test_missing_editorial_guide_is_error(self):
        file = self.root / "graphql" / "README.md"
        file.write_bytes(self.original)
        status, output = self.run_gate(structure)
        self.assertEqual(status, 1)
        self.assertIn("expected exactly one reconstruction guide", output)

    def test_duplicate_editorial_guide_is_error(self):
        file = self.root / "graphql" / "README.md"
        file.write_bytes(file.read_bytes() + sources.BOUNDARY)
        status, output = self.run_gate(structure)
        self.assertEqual(status, 1)
        self.assertIn("expected exactly one reconstruction guide", output)

    def test_missing_required_section_is_error(self):
        file = self.root / "graphql" / "README.md"
        file.write_text(file.read_text().replace(
            "### Learning Resources", "### Helpful Links"
        ))
        status, output = self.run_gate(structure)
        self.assertEqual(status, 1)
        self.assertIn("missing Learning Resources", output)

    def test_broken_new_guide_link_fails(self):
        file = self.root / "mini-framework" / "README.md"
        file.write_text(file.read_text() + "\n[Bad](./absent.md)\n")
        status, output = self.run_gate(structure)
        self.assertEqual(status, 1)
        self.assertIn("absent.md", output)

    def test_broken_historical_link_is_warning(self):
        file = self.root / "graphql" / "README.md"
        file.write_text(file.read_text().replace(
            "# Original task",
            "# Original task\n\n[Old link](../historical-missing.md)"
        ))
        status, output = self.run_gate(structure)
        self.assertEqual(status, 0, output)
        self.assertIn("historical-missing.md", output)
        self.assertIn("WARN:", output)

    def test_tampered_original_statement_fails(self):
        file = self.root / "bomberman-dom" / "README.md"
        file.write_bytes(file.read_bytes().replace(
            b"# Original task", b"# Changed task"
        ))
        status, output = self.run_gate(sources)
        self.assertEqual(status, 1)
        self.assertIn("statement source SHA mismatch", output)

    def test_editorial_change_preserves_source_integrity(self):
        file = self.root / "bomberman-dom" / "README.md"
        file.write_bytes(file.read_bytes() + b"\nAdditional guide detail\n")
        status, output = self.run_gate(sources)
        self.assertEqual(status, 0, output)

    def test_tampered_audit_fails(self):
        file = self.root / "graphql" / "audit" / "README.md"
        file.write_bytes(b"modified-audit")
        status, output = self.run_gate(sources)
        self.assertEqual(status, 1)
        self.assertIn("original audit SHA mismatch", output)

    def test_missing_source_asset_fails_both_gates(self):
        (self.root / "make-your-game" / "resources" / "59fps.jpeg").unlink()
        for module in (sources, structure):
            with self.subTest(module=module.__name__):
                status, output = self.run_gate(module)
                self.assertEqual(status, 1, output)

    def test_fenced_code_sample_link_is_ignored(self):
        file = self.root / "mini-framework" / "README.md"
        file.write_text(file.read_text() +
                        "\n\n```md\n[example](./missing.md)\n```\n")
        status, output = self.run_gate(structure)
        self.assertEqual(status, 0, output)


if __name__ == "__main__":
    unittest.main()
