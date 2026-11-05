# Curriculum Quality Gates — Evidence Ledger

**As of:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Purpose:** Record *verified* checks separately from pending work. This is not a blanket endorsement of all exercise correctness.

## Gate 1 — External URLs and learning resources

**Status: In progress.** The following specific learner-facing URLs were opened and resolved on 2026-11-05. Their current retrieval does **not** imply every deep link, resource across all 404 exercises, or every historical URL has been checked.

| URL | Observed result | Action |
| --- | --- | --- |
| `https://go.dev/ref/spec#Function_types` | Opened official Go specification | Retained |
| `https://pkg.go.dev/slices#SortFunc` | Opened Go standard library slices reference | Retained; reference only, not a license to use helpers in restricted tasks |
| `https://jqlang.org/manual/` | Opened canonical jq manual | Retained |
| `https://jqlang.github.io/jq/manual/` | Redirects to `https://jqlang.org/manual/` | Modern learner-facing copies should prefer the canonical URL; historical source text should not be rewritten |
| `https://flutter.github.io/samples/` | Redirect page pointed to official Flutter learning resources | Updated `RESOURCES.md` link to `https://docs.flutter.dev/resources` |
| `https://docs.flutter.dev/resources` | Opened official Flutter resources page | Canonical resource now in library |
| `https://docs.flutter.dev/learn` | Opened Flutter's learning page | Retained |
| `https://github.com/01-edu/z01` | Opened the original z01 repository | Retained |

**Remaining:** Extract all external URLs from all active exercise READMEs and `RESOURCES.md` (excluding historical/source-archived sections when deciding modern replacements); deduplicate and record HTTP status, canonical redirect target, review date and replacement status. Do not silently remove historical URLs.

## Gate 2 — Source specifications and audits

**Status: In progress.**

Four Go Quest 08 exercise instruction blocks were retrieved from `01-edu/public@master/subjects/<name>/README.md` and compared with the historical source before local editorial annotations, trimming only trailing whitespace.

| Exercise | Official statement comparison | Public audit at `subjects/<name>/audit/README.md` |
| --- | --- | --- |
| `printwordstables` | Exact match | Not found |
| `sortwordarr` | Exact match | Not found |
| `advancedsortwordarr` | Exact match | Not found |
| `abort` | Exact match | Not found |

**Important:** “Audit not found” refers to these precise public paths; it does not mean private evaluator specifications do not exist. This comparison verifies four instruction texts only, not all 404.

**Remaining:** Carry out identical source-text preservation comparisons by Piscine and quest, collect authoritative audit evidence, check each source interface and example, and reconcile renamed or omitted exercises with the original catalog.

## Gate 3 — Prerequisite order and physical placement

**Status: In progress.**

- All 43 quest indexes were previously cross-compared with their 404 indexed exercises. Current strict structural CI has passed; that does not prove semantic placement.
- The four Quest 08 Go tasks were individually reviewed against source contracts. Proposed placements: `printwordstables` after `splitwhitespaces` in Quest 03; `sortwordarr` after `sortintegertable` in Quest 04; `advancedsortwordarr` after `sortwordarr` in Quest 04; `abort` after integer sorting in Quest 04 or after selection/control-flow in Quest 02.
- **No physical move has been performed** for those four exercises. A future migration must preserve source materials and update links, all indexes, relative assets and CI in one validated change.

**Remaining:** Build a checked prerequisite graph for every exercise and its original required helpers. Audit Quest 06 CLI placement and Rust `Scalar` → `Vector`/`Matrix` sequencing.

## Structural CI (separate from these three gates)

GitHub Actions `validate-curriculum.yml` runs `scripts/validate_curriculum.py` and `tools/validate_piscines.py --strict`. Latest successful execution is recorded in [VALIDATION-REPORT.md](./VALIDATION-REPORT.md). Structural CI passing cannot certify every external resource or semantic contract.

## Next audit batch

1. Enumerate all current external URLs and validate them in batches by Piscine, reporting each observed result.
2. Compare Go Quest 01–07 source texts and any available audit material against authoritative originals, starting with shell/file operations and known inconsistent examples.
3. Draft and validate prerequisite movement plan before changing any quest folders.
4. Commit results, update `VALIDATION-REPORT.md`, then **update `../AGENT.md` last** for handoff.
