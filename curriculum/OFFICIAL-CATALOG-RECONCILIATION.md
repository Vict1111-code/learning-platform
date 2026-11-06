# Official 01edu Curriculum — Missing-Project Discovery and Recovery Register

**Established:** 2026-11-06  
**Working branch:** `feat/piscine-progressive-quests`  
**First-party source:** [01-edu/public](https://github.com/01-edu/public) (pin a revision for every inventory run)  
**User archive sources:** [Vict1111-code/01edu_public](https://github.com/Vict1111-code/01edu_public) and [Vict1111-code/Branch-AI](https://github.com/Vict1111-code/Branch-AI)  
**Current target:** [learning-platform](https://github.com/Vict1111-code/learning-platform)

## Important status

**This is an active discovery requirement, not a completed inventory.** The user inspected the official repository and found further projects not yet included locally. Do not assume that existing per-track indexes contain every public project, that every official `subjects/` directory belongs to the Galaxy, or that previous planning counts are definitive.

The GitHub connector used in this batch can read known file paths and search indexed files, but no complete pinned first-party `01-edu/public` recursive tree export was obtained. Therefore **the number and names of all additional missing subjects are currently unverified**. Do not invent missing names, record hypothetical subjects as confirmed, or silently change folder totals.

## Mandatory procedure for every future track

1. **Pin upstream first.** Record `01-edu/public` commit SHA and obtain a complete recursive tree inventory (`git ls-tree -r --name-only <sha> subjects/` from a trusted checked-out clone, or an equivalent first-party GitHub Git Trees API export). If the endpoint is truncated, paginate or use a full clone; never claim completeness from a partial response.
2. **Build the subject roster.** Identify canonical project roots containing `README.md`, nested subprojects, standalone piscine tasks, audits, data directories, sample-only assets, and shared documentation. Only classify an item as an exercise/project when its source evidence supports this. `audit/`, `data/`, fixtures and extension folders are not automatically independent Galaxy nodes.
3. **Inventory the working branch.** Use a recursive tree listing pinned to the current feature branch, not only existing `INDEX.md` tables. Map official source paths to actual curriculum paths, including renamed folders, moved quests and known aliases. Preserve original slugs in the mapping.
4. **Classify each diff explicitly**: `present-exact`, `present-adapted`, `missing-confirmed`, `alias-needs-verification`, `asset-or-reference-only`, `out-of-scope` or `unresolved`. Never infer `missing-confirmed` just by subtracting planning counts. Clearly distinguish official public existence from official Galaxy membership.
5. **Recover confirmed missing projects in the relevant track.** Copy authentic statement, canonical audit, source images, data and relative support files. Keep source bytes reproducible, record upstream blob SHAs and commit IDs, and separately append prerequisites, Skills/Tech Stack/Concepts, exercise outcomes and authoritative learning resources. For large binaries, use verified original links and clearly document whether they are bundled or external.
6. **Respect educational sequencing.** Use the supplied Galaxy screenshot to identify visible group and approximate order. Only assert exact unlock conditions when a first-party dependency source is available. Update QUESTS/INDEX, all links, count ledgers and validation gates atomically when adding a project.
7. **Verify and report.** Run local/CI preservation checks for copied originals, audits, assets, links and navigation; record missing URL/asset/assessor blockers. Update this register and `curriculum/AGENT.md` after **every** implementation batch. Work exclusively on the feature branch; do not merge `master` without instruction.

### Repeatable comparison commands (after both trees are available)

```bash
# Inside a clone of the official upstream repository:
git rev-parse HEAD
git ls-tree -r --name-only HEAD subjects/ > official-subject-files.txt

# Inside a clone of the working learning-platform repository:
git checkout feat/piscine-progressive-quests
git rev-parse HEAD
git ls-tree -r --name-only HEAD curriculum/ > reconstructed-curriculum-files.txt
```

**Caution:** A naive file-path `comm` diff is not a project-level comparison because curriculum directories are reorganized. First extract canonical subject root/slugs and apply a verified upstream-to-curriculum path map; separately detect assets and cross-track duplicates.

## Current evidence and reconciliation queue

| Area | Verified observation | Status / next action |
| --- | --- | --- |
| Go Piscine | 404 currently indexed exercises across eight Piscines including restored official Rust `lalgebra_scalar`; **403** folders were originally reorganized | Expand comparison to all first-party source roots, not only old imported folders |
| Imperative Go | Six parents and 17 extensions = 23 verified local projects; historical `62` planning number is not a verified named subject list | Compare exact upstream slugs before asserting any omitted subjects |
| Architecture Rust | Eight verified local project subjects; older `20` planning figure is unverified | Complete official roster reconciliation |
| Architecture Outer Branch | Four first-party verified projects (`wget`, `system-monitor`, `corewar`, `zappy`); `14` is unverified as a named count | Obtain authoritative Galaxy node roster/edges |
| Video Games | Ten verified local statement/audit pairs; ten named nodes visible in supplied Galaxy screenshot; source origin of exact local bytes not yet matched to official upstream | Locate source archive, enumerate other upstream game subjects and compare to working-tree aliases |
| All remaining paths | Existing category counts are planning estimates | Perform first-party source inventory as each path is opened |

## Project-by-project addition ledger

| Official subject slug | Official source commit and blob | Existing reconstructed path | Classification | Recovery commit | Audit and assets validated |
| --- | --- | --- | --- | --- | --- |
| `lalgebra_scalar` | See Rust Piscine restoration handoff in `AGENT.md`; reconfirm pinned source during global sweep | `00-Piscines/piscine-rust/` (see quest index) | Previously missing; restored | Refer to existing restoration history | Structure documented; full semantic provenance audit still open |
| *(awaiting authoritative recursive tree comparison)* | — | — | unresolved | — | — |

## Completion gate

No path is eligible to be labeled **complete against the public official catalog** until its first-party subject roster, nested extensions, alias mappings, missing-subject recovery log, authentic audit/asset checks and CI status are reconciled to pinned versions. Existing source-preservation and structural checks remain valid within their stated limited scope, but **do not certify inventory completeness**.

**Immediate follow-up:** obtain a complete official `01-edu/public` recursive tree listing and current feature-branch curriculum listing at immutable commit SHAs; generate a subject-root diff, classify every discrepancy, then recover the first confirmed omitted subjects with original artifacts and validation.
