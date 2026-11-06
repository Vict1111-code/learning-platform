#!/usr/bin/env python3
"""Synthetic negative and positive regression tests for five-version AI source gate."""
from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import validate_ai_branch as gate

ACTUAL_BASE = gate.BASE


class AIValidatorTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "09-Artificial-Intelligence"
        self.root.mkdir()
        p = patch.object(gate, "BASE", self.root)
        p.start()
        self.addCleanup(p.stop)
        self.original = b"# Historic local statement\n"
        self.audit = b"# Historic audit\n"
        self.reference = b"# Saved AI Branch copy\n"
        manifest = {"subjects": {}}
        for name in gate.SUBJECTS:
            folder = self.root / name
            (folder / "audit").mkdir(parents=True)
            (folder / "_from-Branch-AI-repo").mkdir()
            guide = "\n\n".join(f"### {heading}\n\nDetails" for heading in gate.HEADINGS)
            (folder / "README.md").write_bytes(
                self.original + gate.BOUNDARY + b"\n\n" + guide.encode() +
                b"\n\n[Audit](./audit/README.md)\n")
            (folder / "audit" / "README.md").write_bytes(self.audit)
            (folder / "_from-Branch-AI-repo" / "README.md").write_bytes(self.reference)
            manifest["subjects"][name] = {
                "local_original_readme": gate.blob_sha(self.original),
                "local_original_audit": gate.blob_sha(self.audit),
                "preserved_branch_ai_copy_readme": gate.blob_sha(self.reference),
                "official_upstream_readme": "a" * 40,
                "official_upstream_audit": "b" * 40,
                "upstream_exact_match": False,
            }
        (self.root / "SOURCE-MANIFEST.json").write_text(json.dumps(manifest))
        for name in gate.DOCS:
            (self.root / name).write_text("[Titanic](./kaggle-titanic/README.md)\n")

    def check(self):
        buf = StringIO()
        with redirect_stdout(buf):
            status = gate.main()
        return status, buf.getvalue()

    def test_root_matches_actual_ai_track(self):
        self.assertEqual(ACTUAL_BASE, Path(gate.__file__).resolve().parents[1]
                         / "curriculum" / "09-Artificial-Intelligence")

    def test_clean_local_fixture_passes(self):
        self.assertEqual(self.check()[0], 0)

    def test_local_source_modification_fails(self):
        p = self.root / "kaggle-titanic" / "README.md"
        p.write_bytes(p.read_bytes().replace(b"# Historic", b"# Corrupted"))
        self.assertIn("local statement Git blob mismatch", self.check()[1])

    def test_audit_modification_fails(self):
        (self.root / "credit-scoring" / "audit" / "README.md").write_text("different")
        self.assertIn("peer-audit Git blob mismatch", self.check()[1])

    def test_archived_reference_modification_fails(self):
        (self.root / "nlp-scraper" / "_from-Branch-AI-repo" / "README.md").write_text("tampered")
        self.assertIn("preserved upstream-reference copy modified", self.check()[1])

    def test_missing_guide_fails(self):
        (self.root / "emotions-detector" / "README.md").write_bytes(self.original)
        self.assertIn("expected exactly one learning-guide boundary", self.check()[1])

    def test_missing_heading_fails(self):
        p = self.root / "sp500-strategies" / "README.md"
        p.write_text(p.read_text().replace("### Learning Resources", "### Other"))
        self.assertIn("missing guide section Learning Resources", self.check()[1])

    def test_broken_editorial_link_fails(self):
        p = self.root / "credit-scoring" / "README.md"
        p.write_text(p.read_text() + "\n[bad](../imaginary/README.md)\n")
        self.assertIn("broken relative link", self.check()[1])

    def test_false_official_parity_fails(self):
        p = self.root / "SOURCE-MANIFEST.json"
        m = json.loads(p.read_text())
        m["subjects"]["kaggle-titanic"]["upstream_exact_match"] = True
        p.write_text(json.dumps(m))
        self.assertIn("must not falsely certify", self.check()[1])

    def test_invented_subject_rejected(self):
        p = self.root / "SOURCE-MANIFEST.json"
        m = json.loads(p.read_text())
        m["subjects"]["fabricated"] = m["subjects"].pop("credit-scoring")
        p.write_text(json.dumps(m))
        self.assertIn("source roster", self.check()[1])

    def test_editorial_only_change_allowed(self):
        p = self.root / "kaggle-titanic" / "README.md"
        p.write_text(p.read_text() + "\nMore training notes\n")
        self.assertEqual(self.check()[0], 0)


if __name__ == "__main__":
    unittest.main()
