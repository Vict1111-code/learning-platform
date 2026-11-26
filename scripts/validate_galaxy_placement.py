#!/usr/bin/env python3
"""Enforce the release-checklist item: Galaxy placement is verified OR explicitly reconstructed.

Checks curriculum/GALAXY-PLACEMENT-REGISTER.json:
- every track (curriculum/NN-*) and every Piscine has exactly one record;
- each record's placement_status is a declared value and its evidence classes are declared;
- no record claims 'verified' while no authoritative Galaxy export is recorded as available
  (guards against silently upgrading inference into fact);
- every quoted dependency edge names existing projects AND the quote really occurs in the
  'from'/'to' statement, so recorded edges stay evidence-backed rather than asserted;
- unit directories exist.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CUR = ROOT / "curriculum"
REG = CUR / "GALAXY-PLACEMENT-REGISTER.json"


def main() -> int:
    reg = json.loads(REG.read_text(encoding="utf-8"))
    errors = []
    statuses = set(reg["status_values"])
    classes = set(reg["evidence_classes"])
    records = {u["unit"]: u for u in reg["units"]}
    if len(records) != len(reg["units"]):
        errors.append("duplicate unit records")

    expected = {f"curriculum/{p.name}" for p in sorted(CUR.iterdir())
                if p.is_dir() and p.name[:2].isdigit() and p.name != "00-Piscines"}
    expected |= {f"curriculum/00-Piscines/{p.name}" for p in sorted((CUR / "00-Piscines").iterdir())
                 if p.is_dir() and p.name.startswith("piscine-")}
    for unit in sorted(expected - set(records)):
        errors.append(f"no Galaxy placement record for {unit}")
    for unit in sorted(set(records) - expected):
        errors.append(f"record for unknown unit {unit}")

    for unit, rec in sorted(records.items()):
        if not (ROOT / unit).is_dir():
            errors.append(f"{unit}: directory missing")
        if rec["placement_status"] not in statuses:
            errors.append(f"{unit}: undeclared placement_status {rec['placement_status']!r}")
        if rec["placement_status"] == "verified" and not reg["authoritative_export_available"]:
            errors.append(f"{unit}: claims 'verified' but no authoritative Galaxy export is recorded")
        if not rec.get("evidence_classes"):
            errors.append(f"{unit}: no evidence_classes recorded")
        for c in rec.get("evidence_classes", []):
            if c not in classes:
                errors.append(f"{unit}: undeclared evidence class {c!r}")
        if not rec.get("notes", "").strip():
            errors.append(f"{unit}: empty notes")

    for edge in reg["dependency_edges"]:
        quote = edge["quote"]
        found = False
        for side in ("from", "to"):
            d = ROOT / edge[side]
            if not d.is_dir():
                errors.append(f"edge {edge['from']} -> {edge['to']}: missing {edge[side]} directory")
                continue
            readme = d / "README.md"
            if readme.is_file() and quote in readme.read_text(encoding="utf-8", errors="replace"):
                found = True
        if not found:
            errors.append(f"edge {edge['from']} -> {edge['to']}: quote not found in either statement")

    for e in errors:
        print("ERROR:", e)
    counts = {}
    for rec in records.values():
        counts[rec["placement_status"]] = counts.get(rec["placement_status"], 0) + 1
    print(f"Galaxy placement: {len(records)} units recorded {counts}, "
          f"{len(reg['dependency_edges'])} evidence-backed edges, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
