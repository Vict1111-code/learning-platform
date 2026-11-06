#!/usr/bin/env python3
"""Deterministic read-only evidence for unresolved Core War/Zappy source questions.

Never extracts or executes archive content. Outputs JSON with exact ZIP paths,
source/audit text flags and the literal ritual-table player requirements.
"""
from __future__ import annotations
import argparse, json, re, zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/"curriculum"/"07-Architecture-Outer-Branch"
PLAY=ROOT/"corewar/data/playground.zip"
ZAPPY=ROOT/"zappy/README.md"
AUDIT=ROOT/"corewar/audit/README.md"

def inspect(root: Path=ROOT) -> dict:
    with zipfile.ZipFile(root/"corewar/data/playground.zip") as z:
        files=sorted(x.filename for x in z.infolist() if not x.is_dir())
        valid=[n for n in files if "players_src/valid/" in n]
        invalid=[n for n in files if "players_src/invalid/" in n]
        ameba=[n for n in files if n.lower().endswith("ameba.s")]
        sources=[n for n in files if n.endswith(".s")]
    subject=(root/"zappy/README.md").read_text().split("\n---\n\n## Reconstruction learning guide")[0]
    # The source uses a markdown table with player counts and '1 > 2' heading.
    rows=[line for line in subject.splitlines() if line.lstrip().startswith("|") and re.search(r"\b(?:1\s*(?:>|→|->|to)\s*2|level\s*1)\b",line,re.I)]
    return {"corewar":{
       "zip_file_count":len(files),
       "reference_binaries":[n for n in files if n.endswith(("asm_ref","vm_ref"))],
       "valid_directory_entries":valid,
       "invalid_directory_count":len(invalid),
       "ameba_source_file_entries":ameba,
       "all_source_files":sources,
       "audit_mentions_valid": "players_src/valid" in (root/"corewar/audit/README.md").read_text(),
       "audit_mentions_ameba": "ameba.s" in (root/"corewar/audit/README.md").read_text(),
       "zip_extracted_or_executed":False
    },"zappy":{
       "subject_two_or_more_rule": "Only after two or more players" in subject,
       "first_level_candidate_rows":rows,
       "audit_asks_to_follow_source_table": "rules exactly the same as in the table" in (root/"zappy/audit/README.md").read_text(),
       "assessor_ruling_available":False
    }}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    report=inspect()
    data=json.dumps(report,indent=2,ensure_ascii=False)
    print(data)
    if args.output: args.output.write_text(data+"\n")
    if not report["corewar"]["audit_mentions_valid"] or not report["corewar"]["audit_mentions_ameba"]:
        raise SystemExit("Canonical audit references unexpectedly changed")

if __name__=="__main__":main()
