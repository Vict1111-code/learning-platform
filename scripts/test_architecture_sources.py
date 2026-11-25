#!/usr/bin/env python3
"""Unit tests for the Architecture official-source integrity gate.

Uses isolated synthetic source files and Git blob SHA calculations. These tests
exercise the verifier itself; the real manifest is checked separately by CI.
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
    from scripts import validate_architecture_sources as source_gate
except ModuleNotFoundError:
    import validate_architecture_sources as source_gate


SUBJECTS = (
    "0-shell", "0-shell/scripting", "0-shell/job-control", "localhost",
    "filler", "smart-road", "rt", "multiplayer-fps"
)


class OriginalSourceIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name) / "curriculum" / "02-Architecture-Rust"
        self.base.mkdir(parents=True)
        base_patch = patch.object(source_gate, "BASE", self.base)
        base_patch.start()
        self.addCleanup(base_patch.stop)

        self.manifest = {"subjects": {}, "assets": {}, "legacy_audits": {}}
        self.raw = b"# Historical instructions\n"
        for subject in SUBJECTS:
            folder = self.base / subject
            (folder / "audit").mkdir(parents=True)
            audit_bytes = ("# Official audit for " + subject + "\n").encode()
            (folder / "README.md").write_bytes(
                self.raw + source_gate.BOUNDARY + b"\n\n### Learning Resources\n"
            )
            (folder / "audit" / "README.md").write_bytes(audit_bytes)
            self.manifest["subjects"][subject] = {
                "readme": source_gate.blob_sha(self.raw),
                "audit": source_gate.blob_sha(audit_bytes)
            }
        for path, data in (
            ("0-shell/scripting/audit.md", b"# Legacy scripting audit\n"),
            ("0-shell/job-control/audit.md", b"# Legacy job control audit\n"),
        ):
            full = self.base / path
            full.write_bytes(data)
            self.manifest["legacy_audits"][path] = source_gate.blob_sha(data)
        image = self.base / "rt" / "raytrace.png"
        image.write_bytes(b"fake-image-fixture")
        self.manifest["assets"]["rt/raytrace.png"] = source_gate.blob_sha(
            image.read_bytes()
        )
        self.save_manifest()

    def save_manifest(self):
        (self.base / "SOURCE-MANIFEST.json").write_text(
            json.dumps(self.manifest), encoding="utf-8"
        )

    def check(self):
        output = StringIO()
        with redirect_stdout(output):
            exit_code = source_gate.main()
        return exit_code, output.getvalue()

    def test_untouched_originals_and_editorial_additions_pass(self):
        result, output = self.check()
        self.assertEqual(result, 0, output)
        self.assertIn("0 errors", output)

    def test_modified_original_instruction_fails(self):
        file = self.base / "smart-road" / "README.md"
        file.write_bytes(file.read_bytes().replace(
            b"Historical instructions", b"Rewritten instructions"))
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("original statement prefix mismatch", output)

    def test_editing_only_editorial_guide_does_not_fail(self):
        file = self.base / "smart-road" / "README.md"
        file.write_bytes(file.read_bytes() + b"\nAdditional editorial detail\n")
        result, output = self.check()
        self.assertEqual(result, 0, output)

    def test_tampered_canonical_audit_fails(self):
        file = self.base / "0-shell" / "audit" / "README.md"
        file.write_bytes(b"# Edited canonical audit\n")
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("canonical audit mismatch", output)

    def test_tampered_legacy_audit_fails(self):
        file = self.base / "0-shell" / "job-control" / "audit.md"
        file.write_bytes(b"# Edited legacy audit\n")
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("official legacy audit mismatch", output)

    def test_missing_legacy_audit_fails(self):
        (self.base / "0-shell" / "job-control" / "audit.md").unlink()
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("official legacy audit missing", output)

    def test_tampered_asset_fails(self):
        (self.base / "rt" / "raytrace.png").write_bytes(b"not-original")
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("original asset mismatch", output)

    def test_missing_canonical_audit_fails(self):
        (self.base / "localhost" / "audit" / "README.md").unlink()
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("original README or audit missing", output)


if __name__ == "__main__":
    unittest.main()
