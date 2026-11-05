# Piscine Restructuring — Validation and Editorial Status

**Branch:** `feat/piscine-progressive-quests`  
**Date:** 2026-11-05  
**Scope:** Eight Piscines only; none of the 14 outer curriculum categories have been restructured in this phase.

## Confirmed structural checks

| Piscine | Original exercise folders | New exercise folders | Original audit files retained unchanged |
| --- | ---: | ---: | ---: |
| Go | 118 | 118 | 0 |
| JavaScript | 98 | 98 | 1 |
| Rust | 88 | 88 | 0 |
| AI | 21 | 21 | 21 |
| Flutter | 22 | 22 | 10 |
| Blockchain | 44 | 44 | 5 |
| UI | 5 | 5 | 16 |
| UX | 7 | 7 | 7 |
| **Total** | **403** | **403** | **60** |

Checks compared each original exercise directory with its location in a quest folder. **No missing source files** were found among 602 original exercise-associated blobs; all 60 original audit files present in those folders had identical blob SHAs. An absence of audit files in the source is **not** evidence that an official audit does not exist elsewhere.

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

Connected GitHub file reads verified that all **43** quest guides across the eight Piscines have the same exercise name sequence as their parent `QUESTS.md` indexes. The indexed counts are Go 118, JavaScript 98, Rust 88, AI 21, Flutter 22, Blockchain 44, UI 5 and UX 7, totaling **403 listed exercises**. This is a **navigation/index consistency check**, not an independent source-blob or full local filesystem verification.

The GitHub Actions curriculum workflow now runs `tools/validate_piscines.py --strict` under `set -o pipefail`; broken local Markdown links, missing exercise READMEs and validator warnings can therefore fail CI instead of being printed without a failing exit code. The revised workflow's **actual result is not yet confirmed**: connected status endpoints currently did not provide an associated successful run.

## Content-quality findings

- Initial generic Go learning annotations incorrectly described Bash, Git, JSON and filesystem exercises as Go syntax or algorithm problems. Source-specific corrections were committed for `introduction`, `to-git-or-not-to-git`, `who-are-you`, `now-get-to-work`, `make-it-better` and `pilot`.
- Several Go pointer exercises were also given unrelated Unicode/string objectives. Corrections were committed for `point`, `pointone`, `ultimatepointone`, `swap`, `divmod` and `ultimatedivmod`.
- `pilot` was moved from the introductory tooling quest into the struct/pointer quest immediately after `point`, because its source specification requires understanding struct field declarations.
- Some UI/UX exercise READMEs contain multiple subtasks; AI also includes an archived source tree. Folder counts are not necessarily task counts.

## Remaining verification before declaring the Piscines complete

- [ ] Review all individual instructions AND their available audits; confirm task-level prerequisites and quest placement.
- [ ] Replace any remaining generic or incorrect learning objectives with exercise-specific ones.
- [ ] Verify all original relative assets and local Markdown links following folder relocation.
- [ ] Run the local validator: `python3 scripts/validate_curriculum.py`.
- [ ] Verify external links across the exercise READMEs; check redirects and removed resources.
- [ ] Cross-check expected exercise counts against the authoritative subject catalog.
- [ ] Review the final Git diff and complete a pull request without merging to `master` until checks pass.

## Resource collection

The [curated learning library](./RESOURCES.md) lists primary references, books, videos, tutorials and public GitHub repositories for all eight Piscines. Selected external links were manually checked on 2026-11-05; the entire link inventory has **not** been exhaustively verified.

## Later tracks (queued, not yet restructured)

01 Imperative; 02 Architecture; 03 Full Stack; 04 Algorithm; 05 AdminSys; 06 Inner Ring; 07 Architecture Outer Branch; 08 Full Stack Side Branch; 09 AI; 10 Video Games; 11 Mobile & Applications; 12 Cybersecurity; 13 Blockchain & Crypto; 14 Cloud DevOps.

Apply the same sequence after the Piscines pass full semantic and link checks: preserve source tasks and audits, build prerequisite-based quest sequences, enrich each README, curate resources, and run validation.
