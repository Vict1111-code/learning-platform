#!/usr/bin/env python3
"""Regression fixtures for source-preserving AdminSys curriculum checks."""
from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import validate_adminsys as gate


class AdminSysValidatorTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "05-AdminSys"
        self.root.mkdir()
        override = patch.object(gate, "BASE", self.root)
        override.start()
        self.addCleanup(override.stop)
        self.original = b"# original instructions\n"
        self.audit = b"# original audit\n"
        self.manifest = {"subjects": {}, "assets": {}}
        for name in gate.SUBJECTS:
            folder = self.root / name
            (folder / "audit").mkdir(parents=True)
            guide = "\n\n".join("### " + h + "\n\nGuidance"
                                  for h in gate.HEADINGS).encode()
            (folder / "README.md").write_bytes(
                self.original + gate.BOUNDARY + b"\n\n" +
                guide + b"\n\n[Audit](./audit/README.md)\n")
            (folder / "audit" / "README.md").write_bytes(self.audit)
            self.manifest["subjects"][name] = {
                "readme": gate.blob_sha(self.original),
                "audit": gate.blob_sha(self.audit),
            }
        for asset in ("linux/tux.png", "login/tron.jpg",
                      "scan/scan1.png", "scan/scan2.png"):
            file = self.root / asset
            file.write_bytes(b"synthetic image")
            self.manifest["assets"][asset] = gate.blob_sha(file.read_bytes())
        for name in ("INDEX.md", "QUESTS.md", "PREREQUISITES.md", "VALIDATION.md"):
            (self.root / name).write_text("[Linux](./linux/README.md)\n")
        self.save_manifest()

    def save_manifest(self):
        (self.root / "SOURCE-MANIFEST.json").write_text(
            json.dumps(self.manifest), encoding="utf-8")

    def check(self):
        out = StringIO()
        with redirect_stdout(out):
            status = gate.main()
        return status, out.getvalue()

    def test_valid_fixture(self):
        self.assertEqual(self.check()[0], 0)

    def test_original_statement_tamper(self):
        file = self.root / "login" / "README.md"
        file.write_bytes(file.read_bytes().replace(b"# original instructions", b"# tampered"))
        self.assertIn("original instruction Git blob SHA mismatch", self.check()[1])
        self.assertEqual(self.check()[0], 1)

    def test_audit_tamper(self):
        (self.root / "linux" / "audit" / "README.md").write_text("changed")
        self.assertIn("original peer audit Git blob SHA mismatch", self.check()[1])

    def test_missing_guide(self):
        (self.root / "scan" / "README.md").write_bytes(self.original)
        self.assertIn("expected exactly one reconstruction guide", self.check()[1])

    def test_missing_section(self):
        file = self.root / "remote" / "README.md"
        file.write_text(file.read_text().replace("### Learning Resources", "### Links"))
        self.assertIn("missing guide section Learning Resources", self.check()[1])

    def test_broken_editorial_link(self):
        file = self.root / "connect" / "README.md"
        file.write_text(file.read_text() + "\n[Missing](./not-here.md)\n")
        self.assertIn("broken relative link", self.check()[1])
        self.assertEqual(self.check()[0], 1)

    def test_historical_source_link_issues_warn(self):
        file = self.root / "linux" / "README.md"
        file.write_bytes(self.original + b"\n[Historical](./absent.md)\n" +
                         file.read_bytes()[len(self.original):])
        status, output = self.check()
        self.assertEqual(status, 1)  # Immutable original SHA also fails.
        self.assertIn("WARN:", output)

    def test_modified_image_fails(self):
        (self.root / "scan" / "scan1.png").write_bytes(b"changed")
        self.assertIn("missing or modified original asset", self.check()[1])

    def test_invented_subject_same_count_fails(self):
        record = self.manifest["subjects"].pop("scan")
        self.manifest["subjects"]["invented"] = record
        self.save_manifest()
        self.assertIn("subject roster differs", self.check()[1])

    def test_editorial_only_change_allowed(self):
        file = self.root / "login" / "README.md"
        file.write_text(file.read_text() + "\nOptional learner note\n")
        self.assertEqual(self.check()[0], 0)


if __name__ == "__main__":
    unittest.main()
