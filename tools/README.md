# Curriculum validation

Run from the repository root:

```bash
python3 tools/validate_piscines.py
python3 tools/validate_piscines.py --strict
```

The report inventories quest and exercise folders, measures learning-section coverage and checks local Markdown links outside the archived AI copy. It does **not** validate HTTP availability, semantic prerequisites, exercise correctness or official 01edu ordering. Those require further review.

A non-strict run prints JSON findings without failing; `--strict` returns nonzero when it discovers missing READMEs, missing indexes or unresolved local links. The exercise-content enrichment remains in progress.
