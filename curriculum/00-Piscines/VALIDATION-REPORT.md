# Piscine Restructuring — Validation and Editorial Status

**Branch:** `feat/piscine-progressive-quests`  
**Date:** 2026-11-05  
**Scope:** Eight Piscines only; none of the 14 outer curriculum categories have been restructured in this phase.

## Confirmed structural checks

| Piscine | Original exercise folders | New exercise folders | Original audit files retained unchanged |
| --- | ---: | ---: | ---: |
| Go | 118 | 118 | 0 |
| JavaScript | 98 | 98 | 1 |
| Rust | 88 | 89 | 0 |
| AI | 21 | 21 | 21 |
| Flutter | 22 | 22 | 10 |
| Blockchain | 44 | 44 | 5 |
| UI | 5 | 5 | 16 |
| UX | 7 | 7 | 7 |
| **Total** | **403** | **404** | **60** |

The original baseline comprised 403 source exercise folders. The reconstructed curriculum now contains **404** because the upstream 01edu `lalgebra_scalar` exercise was recovered and inserted before the dependent Rust vector/matrix tasks. Checks compared each original baseline exercise directory with its location in a quest folder. **No missing source files** were found among 602 original exercise-associated blobs; all 60 original audit files present in those folders had identical blob SHAs. An absence of audit files in the source is **not** evidence that an official audit does not exist elsewhere.

All **449** internal Markdown links in eight Piscine `QUESTS.md` indexes resolved to files in the branch in the spot check.

## Go Piscine verification pass — 2026-11-05

This pass used the connected GitHub repository on `feat/piscine-progressive-quests` (remote file fetches), **not** a local checkout or execution of the Python validator.

| Remote check | Result | Scope / limitation |
| --- | --- | --- |
| Quest guides retrievable | 8 / 8 | All eight Go quest `README.md` files |
| Exercise names in guides | 118 | 118 distinct exercise names in the eight guides |
| Main `QUESTS.md` sequence matches quest guides | 8 / 8 | After fixing Quest 06 links and synchronizing the index |
| Individual exercise READMEs retrieved | 118 / 118 | All 118 paths from the Go quest indexes |
| Original `### Instructions` section present | 118 / 118 | Presence verified, **not** byte-for-byte comparison with the original source |
| Skills, Tech Stack & Concepts present | 118 / 118 | Section presence, **not** a certification of semantic correctness |
| Learning Resources present | 118 / 118 | Section presence, **not** an external URL availability check |
| Simple Markdown relative links in exercise READMEs | None detected | Only `./` and `../` Markdown link syntax scanned; this does not cover every asset reference or HTML |

**Validator hardening:** `scripts/validate_curriculum.py` now checks main-index sequence against individual quest guides and looks for `./` and `../` relative links within exercise READMEs, rather than checking only quest navigation. These new checks still require execution on a full checkout or through CI.

**Corrections made during this verification:**

- Quest 06 had all nine exercise links written without backticks around exercise names, so the existing `EXERCISE` validator regex did not recognize them; the guide links were corrected.
- Quest 06 index order was aligned with its prerequisite-based guide: `enigma`, `comcheck`, `doop`, then `eightqueens` as the recursive capstone.
- Generic Unicode/rune objectives mistakenly appeared in `printcomb`, `printcomb2` and `printcombn`; these have been replaced with the actual digit-combination, ordering and formatting objectives.

**Outstanding:** no execution of `python3 scripts/validate_curriculum.py` has been confirmed on the complete feature-branch checkout; file and audit blob integrity against the original tree has not been rechecked after the latest documentation edits. End-to-end external-link validation, source assets and final semantic prerequisites are also pending. The previous 403-folder/602-blob/60-audit counts remain earlier structural baseline checks, not new checks performed during this pass.

## Repository-wide quest index cross-check — 2026-11-05

Connected GitHub file reads verified that all **43** quest guides across the eight Piscines have the same exercise name sequence as their parent `QUESTS.md` indexes. The indexed counts are Go 118, JavaScript 98, Rust 88, AI 21, Flutter 22, Blockchain 44, UI 5 and UX 7, totaling **403 listed exercises at the time of that cross-check**; the restored `lalgebra_scalar` exercise brings the current index to **404**. This is a **navigation/index consistency check**, not an independent source-blob or full local filesystem verification.

The GitHub Actions curriculum workflow now runs `tools/validate_piscines.py --strict` under `set -o pipefail`; broken local Markdown links, missing exercise READMEs and validator warnings can therefore fail CI instead of being printed without a failing exit code. **Later CI verification:** [GitHub Actions run 41954511524](https://github.com/Vict1111-code/learning-platform/actions/runs/41954511524) finished successfully on commit `c2ee8c7`: 43 quests, **404 exercises**, **404 enriched READMEs**, **0 structural errors**, **0 broken local links** and **0 missing-section warnings**. This confirms the actual two-stage workflow ran, not merely that the script was reviewed.

## Link repair, source recovery and new CI results — 2026-11-05

Initial execution of the strengthened workflow identified 11 broken relative links. After fixing relocated links, restoring missing dependencies and retrieving the AI datasets, the first stage passed. The stricter full-Markdown scan then found an additional set of missing assets and five Go READMEs with malformed link targets. Those were repaired or restored; see [ASSET-PROVENANCE.md](./ASSET-PROVENANCE.md) for the full provenance trail and the distinction between original assets, a public data mirror and the synthetic Flutter movie fixture.

The latest confirmed passing run at the time of this report is [41954511524](https://github.com/Vict1111-code/learning-platform/actions/runs/41954511524), with 404 folders and no structural or local-link errors. The full exercise specifications, external links and placement decisions have **not** yet received final independent semantic audit.

## Exact archived financial inputs recovered — 2026-11-05

- The public wine-quality CSV currently stored under the NumPy exercise was compared with `Vict1111-code/Branch-AI@master/subjects/ai/numpy/data/winequality-red.csv` and has the same Git blob SHA: `9bb4e3cd10475593334526fd8deb9e809800f061`.
- Both original S&P 500 input CSVs were located in the user's archived `Branch-AI` repository and their duplicate historical source locations have **matching Git blob SHAs**. Their original blob IDs and byte lengths appear in `ASSET-PROVENANCE.md`.
- The backtesting exercise now points to these original files, not a third-party mirror. They are **external archival dependencies**, not files embedded in this reconstructed repository, so a learner must download them before local execution.
- The two GitHub Actions runs triggered by the prior report commits (41955391746 and 41955395739) both completed successfully. This verifies strict structural CI for those revisions, but does not validate the numerical contents, all external URLs or pedagogical placement decisions.

## Content-quality findings

- Initial generic Go learning annotations incorrectly described Bash, Git, JSON and filesystem exercises as Go syntax or algorithm problems. Source-specific corrections were committed for `introduction`, `to-git-or-not-to-git`, `who-are-you`, `now-get-to-work`, `make-it-better` and `pilot`.
- Several Go pointer exercises were also given unrelated Unicode/string objectives. Corrections were committed for `point`, `pointone`, `ultimatepointone`, `swap`, `divmod` and `ultimatedivmod`.
- `pilot` was moved from the introductory tooling quest into the struct/pointer quest immediately after `point`, because its source specification requires understanding struct field declarations.
- Some UI/UX exercise READMEs contain multiple subtasks; AI also includes an archived source tree. Folder counts are not necessarily task counts.

## Latest passing CI and asset integrity — 2026-11-05

- [GitHub Actions run 41954727158](https://github.com/Vict1111-code/learning-platform/actions/runs/41954727158) completed with conclusion **success** on commit `1d15d34148f4351be7c3665d83a2cb29bebedebb`. Both workflow job stages, curriculum ordering/navigation and strict local-link/README coverage, concluded successfully.
- Git tree SHA checks independently confirmed that the **nine restored `Branch-AI` assets** listed in `ASSET-PROVENANCE.md` match their source blob SHAs byte-for-byte (9/9; complete, nontruncated recursive tree responses).
- External URLs, the fidelity of third-party/synthetic datasets and exercise-by-exercise semantic source/audit comparisons remain outstanding.

## Three quality gates — focused verification batch, 2026-11-05

- Created [QUALITY-GATES.md](./QUALITY-GATES.md) as the verified evidence ledger for live URLs, exact source-text checks, audit availability and semantic prerequisites.
- Confirmed several primary resource URLs directly, including canonical Go specification/slices, jq documentation and Flutter documentation. The old `flutter.github.io/samples/` resource redirects and the library now uses the current official `docs.flutter.dev/resources` link. **This is a sample, not a full external URL inventory.**
- Compared original instruction text for the four provisional Go Quest 08 exercises to `01-edu/public@master/subjects/<exercise>/README.md`: **4 of 4 exact matches**, after trimming only trailing whitespace. Public `audit/README.md` was not found at these four precise source paths.
- Updated the Go Quest 08 guide with an explicit, source-grounded dependency/placement assessment. No physical folder moves were made; cross-quest link integrity needs to be preserved during any future migration.
- **Still pending:** exhaustive URL checks, remaining 400 exercise source/audit comparisons and final prerequisite graph review. Structural CI does not cover these editorial gates.

## Go Quest 01 — Source preservation and targeted external links, 2026-11-05

- Compared all **19** Quest 01 instructions to the official `01-edu/public` corresponding subject texts: **19/19 retained**, after restoring the accidentally omitted historical original in the GitHub-adapted `introduction` README. Comparison was content inclusion with trailing whitespace disregarded, not automated solution grading.
- Queried the corresponding official public `audit/README.md` paths: none of the 19 yielded a public audit at those exact locations; private or differently stored audits may still exist.
- Confirmed the pinned `akabab/superhero-api@0.3.0` JSON dataset via independent web retrieval and changed the three adapted Quest 01 superhero tasks to prefer that reproducible URL. The old unversioned GitHub Pages endpoint was not retrievable by the checker and must not be called definitively broken.
- Replaced the older redirecting jq manual URL with its canonical `https://jqlang.org/manual/` in the three current adaptations; historical original source text remains untouched.
- See [QUALITY-GATES.md](./QUALITY-GATES.md) for checked URLs, indeterminate GNU manual requests and source/audit-path scope.
- **Remaining:** exhaustive external URL inventory and verification across the other exercises, source/audit comparisons for Go Quests 02–07 and other Piscines, prerequisite graph checks and eventual relocation of the provisional Quest 08 exercises.

## Remaining verification before declaring the Piscines complete

- [ ] Review all individual instructions AND their available audits; confirm task-level prerequisites and quest placement.
- [ ] Replace any remaining generic or incorrect learning objectives with exercise-specific ones.
- [x] Resolve structural local Markdown link failures and missing asset targets detected by the strict CI scan; note the synthetic Flutter fixture and third-party sources in ASSET-PROVENANCE.md. Original historical asset equivalence remains pending.
- [x] Execute both curriculum validators on GitHub Actions (passing run 41954511524; full local clone still not tested here).
- [ ] Verify external links across the exercise READMEs; check redirects and removed resources.
- [ ] Cross-check expected exercise counts against the authoritative subject catalog.
- [ ] Review the final Git diff and complete a pull request without merging to `master` until checks pass.

## Resource collection

The [curated learning library](./RESOURCES.md) lists primary references, books, videos, tutorials and public GitHub repositories for all eight Piscines. Selected external links were manually checked on 2026-11-05; the entire link inventory has **not** been exhaustively verified.

## Later tracks (queued, not yet restructured)

01 Imperative; 02 Architecture; 03 Full Stack; 04 Algorithm; 05 AdminSys; 06 Inner Ring; 07 Architecture Outer Branch; 08 Full Stack Side Branch; 09 AI; 10 Video Games; 11 Mobile & Applications; 12 Cybersecurity; 13 Blockchain & Crypto; 14 Cloud DevOps.

Apply the same sequence after the Piscines pass full semantic and link checks: preserve source tasks and audits, build prerequisite-based quest sequences, enrich each README, curate resources, and run validation.
