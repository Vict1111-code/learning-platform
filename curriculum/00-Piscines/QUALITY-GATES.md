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

### Go Quest 01 — Targeted external URL check (2026-11-05)

This check covered a **selected set** of Quest 01 URLs, not every external link in the eight Piscines.

| URL | Observed result | Resolution |
| --- | --- | --- |
| `https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git` | Opened GitHub documentation successfully | Keep; confirms GitHub CLI / Git Credential Manager guidance |
| `https://docs.github.com/en/github-cli/github-cli/quickstart` | Opened GitHub CLI quickstart successfully | Keep |
| `https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api/all.json` | Successfully retrieved complete public JSON dataset | Make the preferred, pinned input for all three adapted Quest 01 superhero tasks |
| `https://akabab.github.io/superhero-api/api/all.json` | Web retrieval could not access endpoint | Do not declare it dead; use verified pinned CDN as default instead |
| `https://github.com/akabab/superhero-api/blob/master/api/readme.md` | Opened project API documentation successfully | Keep |
| `https://jqlang.github.io/jq/manual/` | Redirected to `https://jqlang.org/manual/` | Updated three adapted Quest 01 exercise resource links to canonical URL |
| `https://go.dev/ref/spec#Rune_literals` | Opened current official Go specification | Keep |
| `https://pkg.go.dev/cmd/go#hdr-Compile_packages_and_dependencies` | Opened Go command reference | Keep |
| GNU Coreutils `Sorting-the-output.html` and `ls-invocation.html`, GNU Findutils `find.html` | Web retrieval timed out; **not confirmed broken** | Retry from alternative networks and/or inspect canonical GNU manual links in a later batch |

**Resolution distinction:** a timeout or inaccessible response in the verification browser is not conclusive evidence that a public resource is broken. Preserve historical source references verbatim; modernize only the independent learner-facing guidance.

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

### Go Quest 01 — Original statement and audit-path comparison (2026-11-05)

- Compared the **19** Go Quest 01 reconstructed READMEs against `01-edu/public@master/subjects/<exercise>/README.md`. All **19 official statement texts** are now present verbatim (ignoring only trailing whitespace), including the historical portions of the GitHub-adapted exercises.
- A preservation regression was detected in `introduction/README.md`: the GitHub adaptation had **lost** its original Gitea instruction appendix. The official source block was restored verbatim, without removing the independent GitHub instructions, and re-fetched to confirm inclusion.
- Probed `01-edu/public@master/subjects/<exercise>/audit/README.md` for all 19 exercise names: **0 public audit files found at these exact paths**. This does not imply official grading checks do not exist elsewhere.
- The original course's `((DOMAIN))` URLs remain historical placeholders inside preserved statements. Independent GitHub variants use a verifiable pinned public dataset.
- Source-text preservation is not equivalent to evaluating a learner solution or testing every example. Go Quests 02–07 still need equivalent source/audit comparisons.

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
