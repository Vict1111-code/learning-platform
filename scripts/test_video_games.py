"""Regression checks for Video Games local source integrity."""
import json
import tempfile
import unittest
from pathlib import Path
from scripts.validate_video_games import blob_sha, validate

class VideoGamesTests(unittest.TestCase):
    def fixture(self, root):
        base = Path(root)
        project = base / "widget-factory"
        (project / "audit").mkdir(parents=True)
        (base / "INDEX.md").write_text("`widget-factory`", encoding="utf-8")
        (base / "QUESTS.md").write_text("[Widget](./widget-factory/README.md)", encoding="utf-8")
        src = b"# Widget Factory"
        audit = b"# Audit"
        (project / "README.md").write_bytes(src)
        (project / "audit" / "README.md").write_bytes(audit)
        data = {
            "source_status": "local_snapshot_only_not_upstream_authenticated",
            "projects": {"widget-factory": {
                "statement_git_blob_sha": blob_sha(src),
                "audit_git_blob_sha": blob_sha(audit),
                "first_party_upstream_verified": False,
            }},
            "local_assets": {},
            "required_dependency_edges": [["widget-factory", "zombie-ai"]],
        }
        mf = base / "manifest.json"
        mf.write_text(json.dumps(data), encoding="utf-8")
        return base, mf

    def test_standard_git_blob(self):
        self.assertEqual(blob_sha(b"hello\n"), "ce013625030ba8dba906f756967f9e9ca394464a")

    def test_tampered_statement_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            base, mf = self.fixture(temp)
            (base / "widget-factory" / "README.md").write_text("tampered")
            problems, _ = validate(base, mf)
            self.assertTrue(any("Changed local snapshot" in p for p in problems))

    def test_fake_upstream_certification_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            base, mf = self.fixture(temp)
            data = json.loads(mf.read_text())
            data["projects"]["widget-factory"]["first_party_upstream_verified"] = True
            mf.write_text(json.dumps(data))
            problems, _ = validate(base, mf)
            self.assertTrue(any("upstream verification" in p for p in problems))

    def test_navigation_missing_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            base, mf = self.fixture(temp)
            (base / "QUESTS.md").write_text("nothing")
            problems, _ = validate(base, mf)
            self.assertTrue(any("missing navigation link" in p for p in problems))

    def test_source_link_warning_not_external(self):
        with tempfile.TemporaryDirectory() as temp:
            base, mf = self.fixture(temp)
            src = b"[image](./missing.png) [external](https://example.org/a)\n"
            (base / "widget-factory" / "README.md").write_bytes(src)
            data = json.loads(mf.read_text())
            data["projects"]["widget-factory"]["statement_git_blob_sha"] = blob_sha(src)
            mf.write_text(json.dumps(data))
            _, warnings = validate(base, mf)
            self.assertTrue(any("missing.png" in p for p in warnings))
            self.assertFalse(any("https://example.org" in p for p in warnings))

if __name__ == "__main__":
    unittest.main()
