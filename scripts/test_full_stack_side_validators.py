#!/usr/bin/env python3
"""Synthetic fixtures for the FullStackSide original-source and navigation validator."""
from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from scripts import validate_full_stack_side as gate

CONFIGURED_BASE = gate.BASE


class FullStackSideValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "08-Full-Stack-Side-Branch"
        self.root.mkdir()
        p = patch.object(gate, "BASE", self.root)
        p.start()
        self.addCleanup(p.stop)
        self.original = b"# official statement\n"
        self.audit = b"# official audit\n"
        manifest = {"subjects": {}, "assets": {}, "fixtures": {}}
        for subject in gate.SUBJECTS:
            path = self.root / subject
            (path / "audit").mkdir(parents=True)
            editorial = "\n\n".join(
                "### " + heading + "\n\nLearning notes"
                for heading in gate.HEADINGS
            ).encode()
            (path / "README.md").write_bytes(
                self.original + gate.BOUNDARY +
                b"\n\n" + editorial + b"\n\n[Audit](./audit/README.md)\n"
            )
            (path / "audit" / "README.md").write_bytes(self.audit)
            manifest["subjects"][subject] = {
                "readme": gate.blob_sha(self.original),
                "audit": gate.blob_sha(self.audit),
            }
        for rel in gate.FIXTURES:
            path = self.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"# original fixture bytes\n")
            manifest["fixtures"][rel] = gate.blob_sha(path.read_bytes())
        (self.root / "SOURCE-MANIFEST.json").write_text(json.dumps(manifest))
        for doc in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "MISSING-EXAMPLES.md", "VALIDATION.md"):
            (self.root / doc).write_text("[Mister Quiz](./mister-quiz/README.md)\n")

    def result(self):
        output = StringIO()
        with redirect_stdout(output):
            status = gate.main()
        return status, output.getvalue()

    def test_actual_track_root(self):
        self.assertEqual(
            CONFIGURED_BASE,
            Path(gate.__file__).resolve().parents[1] / "curriculum" / "08-Full-Stack-Side-Branch",
        )

    def test_pristine_subjects_pass(self):
        self.assertEqual(self.result()[0], 0)

    def test_edited_official_statement_fails(self):
        file = self.root / "shop" / "README.md"
        file.write_bytes(file.read_bytes().replace(
            b"# official statement", b"# changed statement"))
        status, out = self.result()
        self.assertEqual(status, 1)
        self.assertIn("instruction blob SHA mismatch", out)

    def test_edited_audit_fails(self):
        file = self.root / "netfix" / "audit" / "README.md"
        file.write_text("tampered")
        status, out = self.result()
        self.assertEqual(status, 1)
        self.assertIn("audit blob SHA mismatch", out)

    def test_missing_guide_fails(self):
        (self.root / "mister-quiz" / "README.md").write_bytes(self.original)
        status, out = self.result()
        self.assertEqual(status, 1)
        self.assertIn("expected exactly one reconstruction guide", out)

    def test_missing_section_fails(self):
        file = self.root / "stock-exchange-sim" / "README.md"
        file.write_text(file.read_text().replace(
            "### Learning Resources", "### More Links"))
        status, out = self.result()
        self.assertEqual(status, 1)
        self.assertIn("missing guide section Learning Resources", out)

    def test_missing_editorial_link_fails(self):
        file = self.root / "shop" / "README.md"
        file.write_text(file.read_text() + "\n[Invalid](./missing.md)\n")
        status, out = self.result()
        self.assertEqual(status, 1)
        self.assertIn("missing relative link", out)

    def test_missing_historical_link_is_only_warning(self):
        file = self.root / "mister-quiz" / "README.md"
        file.write_bytes(self.original + b"[Old](./missing.md)\n" +
                         file.read_bytes()[len(self.original):])
        status, out = self.result()
        self.assertEqual(status, 1)  # Original SHA protection still detects edits.
        self.assertIn("missing relative link", out)
        self.assertIn("WARN:", out)

    def test_extra_or_missing_roster_fails(self):
        path = self.root / "SOURCE-MANIFEST.json"
        data = json.loads(path.read_text())
        record = data["subjects"].pop("stock-exchange-sim")
        data["subjects"]["imaginary-task"] = record
        path.write_text(json.dumps(data))
        status, out = self.result()
        self.assertEqual(status, 1)
        self.assertIn("subject roster mismatch", out)

    def test_restored_fixture_tampering_fails(self):
        file = self.root / "stock-exchange-sim/examples/simple/simple.log"
        file.write_bytes(b"altered fixture")
        status, output = self.result()
        self.assertEqual(status, 1)
        self.assertIn("altered original fixture", output)

    def test_missing_large_fertilizer_log_fails(self):
        file = self.root / "stock-exchange-sim/examples/fertilizer/fertilizer.log"
        file.unlink()
        status, output = self.result()
        self.assertEqual(status, 1)
        self.assertIn("missing or altered original fixture", output)

    def test_fixture_roster_substitution_fails(self):
        path = self.root / "SOURCE-MANIFEST.json"
        data = json.loads(path.read_text())
        value = data["fixtures"].pop("stock-exchange-sim/examples/simple/simple")
        data["fixtures"]["stock-exchange-sim/examples/imaginary"] = value
        path.write_text(json.dumps(data))
        status, output = self.result()
        self.assertEqual(status, 1)
        self.assertIn("fixture roster mismatch", output)

    def test_editorial_addition_preserves_hash(self):
        file = self.root / "shop" / "README.md"
        file.write_text(file.read_text() + "\nExtra editorial note\n")
        self.assertEqual(self.result()[0], 0)


if __name__ == "__main__":
    unittest.main()
