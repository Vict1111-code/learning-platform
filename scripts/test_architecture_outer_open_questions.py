#!/usr/bin/env python3
"""Synthetic source-vs-audit fixture evidence tests, with no extraction/execution."""
import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
from scripts import audit_architecture_outer_open_questions as checker

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        (self.root/"corewar/data").mkdir(parents=True)
        (self.root/"corewar/audit").mkdir()
        (self.root/"zappy/audit").mkdir(parents=True)
        (self.root/"corewar/audit/README.md").write_text("players_src/valid ameba.s")
        (self.root/"zappy/audit/README.md").write_text("rules exactly the same as in the table")
        (self.root/"zappy/README.md").write_text(
            "Only after two or more players are on the same square\n"
            "| Level | Number of Players | jade |\n"
            "|  1-2  | 1 | 1 |\n"
            "\n---\n\n## Reconstruction learning guide\n")
        with zipfile.ZipFile(self.root/"corewar/data/playground.zip","w") as z:
            z.writestr("playground/asm_ref","inert")
            z.writestr("playground/players_src/invalid/bad.s","invalid")

    def test_unmatched_fixture_paths_are_reported(self):
        x=checker.inspect(self.root)
        self.assertEqual(x["corewar"]["valid_directory_entries"],[])
        self.assertEqual(x["corewar"]["ameba_source_file_entries"],[])
        self.assertEqual(x["corewar"]["invalid_directory_count"],1)
        self.assertTrue(x["zappy"]["subject_two_or_more_rule"])
        self.assertEqual(x["zappy"]["first_level_candidate_rows"],["|  1-2  | 1 | 1 |"])

    def test_valid_directory_and_ameba_would_be_detected(self):
        with zipfile.ZipFile(self.root/"corewar/data/playground.zip","a") as z:
            z.writestr("playground/players_src/valid/good.s","good")
            z.writestr("playground/players_src/ameba.s","good")
        x=checker.inspect(self.root)
        self.assertEqual(len(x["corewar"]["valid_directory_entries"]),1)
        self.assertEqual(len(x["corewar"]["ameba_source_file_entries"]),1)

if __name__=="__main__":unittest.main()
