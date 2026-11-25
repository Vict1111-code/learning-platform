#!/usr/bin/env python3
"""Synthetic source/fixture integrity regression tests for the Inner Ring."""
from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import validate_inner_ring as gate


class InnerRingValidatorTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "06-Inner-Ring-Imperative-Algorithm"
        self.root.mkdir()
        patched = patch.object(gate, "BASE", self.root)
        patched.start()
        self.addCleanup(patched.stop)
        self.original = b"# Original 01edu exercise\n"
        self.audit = b"# Canonical audit\n"
        self.manifest = {"subjects": {}, "fixtures": {}, "assets": {}}
        for name in gate.SUBJECTS:
            folder = self.root / name
            (folder / "audit").mkdir(parents=True)
            guide = "\n\n".join(f"### {h}\n\nExercise guidance" for h in gate.HEADINGS)
            (folder / "README.md").write_bytes(
                self.original + gate.BOUNDARY + b"\n\n" + guide.encode() +
                b"\n\n[Audit](./audit/README.md)\n")
            (folder / "audit" / "README.md").write_bytes(self.audit)
            self.manifest["subjects"][name] = {
                "readme": gate.blob_sha(self.original), "audit": gate.blob_sha(self.audit)
            }
        for rel in gate.FIXTURES:
            path = self.root / rel
            path.parent.mkdir(parents=True)
            path.write_bytes(b"# Fixture original\n")
            self.manifest["fixtures"][rel] = gate.blob_sha(path.read_bytes())
        for name in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "AUDIT-MATRIX.md", "GALAXY-PLACEMENT-REVIEW.md", "VALIDATION.md"):
            (self.root / name).write_text("[Tetris](./tetris-optimizer/README.md)\n")
        self.save()

    def save(self):
        (self.root / "SOURCE-MANIFEST.json").write_text(json.dumps(self.manifest))

    def run_gate(self):
        out = StringIO()
        with redirect_stdout(out):
            result = gate.main()
        return result, out.getvalue()

    def test_original_fixture_passes(self):
        self.assertEqual(self.run_gate()[0], 0)

    def test_source_changes_are_rejected(self):
        path = self.root / "push-swap" / "README.md"
        path.write_bytes(path.read_bytes().replace(b"# Original", b"# Altered"))
        self.assertIn("statement Git blob SHA mismatch", self.run_gate()[1])

    def test_audit_changes_are_rejected(self):
        (self.root / "net-cat" / "audit" / "README.md").write_text("altered")
        self.assertIn("original audit Git blob SHA mismatch", self.run_gate()[1])

    def test_missing_guide_is_rejected(self):
        (self.root / "my-ls-1" / "README.md").write_bytes(self.original)
        self.assertIn("expected exactly one reconstruction guide", self.run_gate()[1])

    def test_missing_guide_heading_is_rejected(self):
        path = self.root / "atm-management-system" / "README.md"
        path.write_text(path.read_text().replace("### Learning Resources", "### Links"))
        self.assertIn("missing guide section Learning Resources", self.run_gate()[1])

    def test_edited_fixture_is_rejected(self):
        path = self.root / "tetris-optimizer" / "hardexam" / "README.md"
        path.write_text("not canonical")
        self.assertIn("original Tetris fixture missing or changed", self.run_gate()[1])

    def test_missing_fixture_is_rejected(self):
        (self.root / "tetris-optimizer" / "badformat" / "README.md").unlink()
        self.assertIn("original Tetris fixture missing or changed", self.run_gate()[1])

    def test_fabricated_project_with_same_count_is_rejected(self):
        record = self.manifest["subjects"].pop("net-cat")
        self.manifest["subjects"]["invented-subject"] = record
        self.save()
        self.assertIn("subject roster differs", self.run_gate()[1])

    def test_broken_editorial_link_is_rejected(self):
        path = self.root / "push-swap" / "README.md"
        path.write_text(path.read_text() + "\n[Broken](./missing.md)\n")
        self.assertIn("broken relative link", self.run_gate()[1])

    def test_historical_link_warning_is_not_a_guide_link_error(self):
        # Synthetic historic link changes invalidate original SHA, as intended.
        path = self.root / "net-cat" / "README.md"
        path.write_bytes(self.original + b"[Old](./nonexistent.md)\n" +
                         path.read_bytes()[len(self.original):])
        status, out = self.run_gate()
        self.assertEqual(status, 1)
        self.assertIn("WARN:", out)

    def test_missing_audit_matrix_is_rejected(self):
        (self.root / "AUDIT-MATRIX.md").unlink()
        status, out = self.run_gate()
        self.assertEqual(status, 1)
        self.assertIn("AUDIT-MATRIX.md: missing track documentation", out)

    def test_broken_galaxy_review_link_is_rejected(self):
        path = self.root / "GALAXY-PLACEMENT-REVIEW.md"
        path.write_text(path.read_text() + "\n[Broken](./missing-node-export.json)\n")
        status, out = self.run_gate()
        self.assertEqual(status, 1)
        self.assertIn("missing-node-export.json", out)

    def test_new_editorial_notes_do_not_modify_source_hash(self):
        path = self.root / "net-cat" / "README.md"
        path.write_text(path.read_text() + "\nFurther learning notes\n")
        self.assertEqual(self.run_gate()[0], 0)


if __name__ == "__main__":
    unittest.main()
