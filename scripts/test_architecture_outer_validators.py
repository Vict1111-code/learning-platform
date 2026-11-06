#!/usr/bin/env python3
"""Synthetic integrity tests for Architecture Outer Branch original sources."""
from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import validate_architecture_outer as gate

REAL_BASE = gate.BASE


class ArchitectureOuterValidatorTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / "07-Architecture-Outer-Branch"
        self.root.mkdir()
        p = patch.object(gate, "BASE", self.root)
        p.start()
        self.addCleanup(p.stop)
        self.original = b"# Original statement\n"
        self.audit = b"# Original audit\n"
        self.asset_data = b"original image / config bytes"
        self.manifest = {"subjects": {}, "assets": {}}
        for name in gate.SUBJECTS:
            folder = self.root / name
            (folder / "audit").mkdir(parents=True)
            guide = "\n\n".join(f"### {h}\n\nEditorial notes" for h in gate.HEADINGS)
            (folder / "README.md").write_bytes(self.original + gate.BOUNDARY +
                b"\n\n" + guide.encode() + b"\n\n[Audit](./audit/README.md)\n")
            (folder / "audit" / "README.md").write_bytes(self.audit)
            self.manifest["subjects"][name] = {
                "readme": gate.blob_sha(self.original), "audit": gate.blob_sha(self.audit),
            }
        for rel in gate.ASSETS:
            p = self.root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(self.asset_data)
            self.manifest["assets"][rel] = gate.blob_sha(self.asset_data)
        for name in gate.DOCS:
            (self.root / name).write_text("[Corewar](./corewar/README.md)\n")
        self.save_manifest()

    def save_manifest(self):
        (self.root / "SOURCE-MANIFEST.json").write_text(json.dumps(self.manifest))

    def check(self):
        output = StringIO()
        with redirect_stdout(output):
            result = gate.main()
        return result, output.getvalue()

    def test_actual_track_root(self):
        self.assertEqual(REAL_BASE, Path(gate.__file__).resolve().parents[1]
                         / "curriculum" / "07-Architecture-Outer-Branch")

    def test_clean_fixture_passes(self):
        self.assertEqual(self.check()[0], 0)

    def test_statement_tamper_rejected(self):
        file = self.root / "wget" / "README.md"
        file.write_bytes(file.read_bytes().replace(b"# Original", b"# Altered"))
        self.assertIn("original statement Git blob SHA mismatch", self.check()[1])

    def test_audit_tamper_rejected(self):
        (self.root / "corewar" / "audit" / "README.md").write_text("not original")
        self.assertIn("original audit Git blob SHA mismatch", self.check()[1])

    def test_original_gif_tamper_rejected(self):
        (self.root / "system-monitor" / "network.gif").write_bytes(b"modified")
        self.assertIn("original asset missing or modified", self.check()[1])

    def test_missing_config_rejected(self):
        (self.root / "corewar" / "data" / "config.md").unlink()
        self.assertIn("original asset missing or modified", self.check()[1])

    def test_missing_original_playground_zip_rejected(self):
        (self.root / "corewar" / "data" / "playground.zip").unlink()
        self.assertIn("original asset missing or modified", self.check()[1])

    def test_wrong_subject_roster_rejected(self):
        self.manifest["subjects"]["invented"] = self.manifest["subjects"].pop("zappy")
        self.save_manifest()
        self.assertIn("subject roster differs", self.check()[1])

    def test_wrong_asset_roster_rejected(self):
        self.manifest["assets"]["fictitious.png"] = self.manifest["assets"].pop("zappy/sound.png")
        self.save_manifest()
        self.assertIn("original asset roster differs", self.check()[1])

    def test_missing_guide_rejected(self):
        (self.root / "zappy" / "README.md").write_bytes(self.original)
        self.assertIn("expected exactly one reconstruction guide", self.check()[1])

    def test_missing_guide_heading_rejected(self):
        p = self.root / "wget" / "README.md"
        p.write_text(p.read_text().replace("### Learning Resources", "### Links"))
        self.assertIn("missing guide section Learning Resources", self.check()[1])

    def test_broken_editorial_link_rejected(self):
        p = self.root / "system-monitor" / "README.md"
        p.write_text(p.read_text() + "\n[bad](./missing_file.md)\n")
        self.assertIn("broken relative link ./missing_file.md", self.check()[1])

    def test_broken_navigation_link_rejected(self):
        p = self.root / "QUESTS.md"
        p.write_text("[bad](./missing_quest.md)\n")
        self.assertIn("broken relative link ./missing_quest.md", self.check()[1])

    def test_editorial_notes_are_allowed(self):
        p = self.root / "wget" / "README.md"
        p.write_text(p.read_text() + "\nMore learning notes.\n")
        self.assertEqual(self.check()[0], 0)

    def test_historical_original_broken_link_warning_only(self):
        p = self.root / "corewar" / "README.md"
        p.write_bytes(self.original + b"[Historical](./nonexistent)\n" +
                      p.read_bytes()[len(self.original):])
        _, report = self.check()
        self.assertIn("WARN:", report)


if __name__ == "__main__":
    unittest.main()
