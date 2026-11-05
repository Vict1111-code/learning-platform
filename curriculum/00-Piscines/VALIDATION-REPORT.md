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
