# Official 01edu Curriculum — Missing-Project Discovery and Recovery Register

**Established:** 2026-11-06  
**Working branch:** `feat/piscine-progressive-quests`  
**First-party source:** [01-edu/public](https://github.com/01-edu/public) (pin a revision for every inventory run)  
**User archive sources:** [Vict1111-code/01edu_public](https://github.com/Vict1111-code/01edu_public) and [Vict1111-code/Branch-AI](https://github.com/Vict1111-code/Branch-AI)  
**Current target:** [learning-platform](https://github.com/Vict1111-code/learning-platform)

## Verified pinned first-pass inventory — 2026-11-06

An authoritative **non-truncated** first-party Git Trees API inventory is now available, contrary to the earlier discovery limitation:

- Official `01-edu/public` commit `cf255dd85e85da3dfd55aee4873c89b25c14b04c`, `subjects/` tree SHA `b78ec066b3c1123fc72c65d983aa5190c3f29d79`: **807 immediate entries**, of which **801 are directories**. An upstream directory is not automatically a Galaxy project.
- Reconstructed `learning-platform` feature branch comparison baseline commit `69983e2d3047305f48975f195dc3797f76b1341a`, `curriculum/` tree SHA `3c9859df69cf89b4e0f91b88844d7c3898e7b8df`: **15 track/Piscine subtrees** fetched recursively, **all non-truncated**.
- First-pass exact-name directory-segment intersection: **346** upstream names found somewhere under the curriculum, **455** upstream names without an exact-name match. These are **455 candidate differences, NOT 455 certified missing projects**. Renames, aliases, source-only helpers, non-Galaxy subjects and path semantics still require manual classification; present names do not certify source equivalence.
- Complete snapshot evidence: [OFFICIAL-SUBJECT-DIFF-2026-11-06.json](./OFFICIAL-SUBJECT-DIFF-2026-11-06.json) (first-pass commit `b67eb71`). This result is tied to the pinned baseline before new recovery commits and must **not** be reported as a live current-branch count.

**First individually verified recoveries:** Official `subjects/btreeapplypreorder`, `subjects/btreeapplypostorder` and `subjects/btreesearchitem` were each confirmed as original official Go exercises, absent by slug in the pinned baseline, and restored with original README bytes plus separately marked editorial learning guides into Go Piscine Quest 05. Their original upstream Git blob hashes are `5c9f154a68298d1bc8ecc5b501603d4123be6556`, `4c5f6121bc9987491dc681642d61c728bb8cda02`, and `a364f57a5207d0f9eed2f5e19816539bd3e62211`, respectively. The expected `subjects/<slug>/audit/README.md` paths have **not** been established as available; no private audits or assets were invented. New source-prefix validation: `scripts/validate_recovered_go_bst.py`, included in curriculum CI. Go Piscine indexed folders should increase from 118 to **121**, and all Piscine exercise folders from 404 to **407**, pending post-commit CI confirmation.

**Additional manual-review candidate:** `btreeprintroot` is also present officially but its published example uses `printRoot` while expected function declares `PrintRoot` with a different tree shape from the other Quest 05 subjects; hold for separate semantic placement/source-contract investigation rather than silently altering it.

### Further Go Piscine recovery batch (2026-11-06)

Ten more source-backed original Go exercises were located in the pinned official directory tree and recovered: `alphacount`, `checknumber`, `countalpha`, `countcharacter`, `cameltosnakecase` (Quest 03), `addfront`, `countnegative`, `chunk` (Quest 04), and `digitlen`, `canjump` (Quest 06). Pinned official subject directories contained **ten README.md files and seven source main.go examples**, but **no audit/ directories**. All seventeen original files are preserved; editorial guides follow the source boundary. `RECOVERED-EXERCISES-2026-11-06.json` pins the exact original blob SHA for each; `scripts/validate_recovered_go_exercises.py` checks original prefixes, runners, and quest navigation in CI.

**Functional caveats:** `alphacount` and `countalpha` are distinct official subjects with overlapping learning outcomes; they were not consolidated. `canjump` demands **exact** jumps, not maximum allowed jumps. The `chunk` output is side-effect printing, not a returned slice. Do not overwrite these contracts to match conventional algorithms.

From the **original pinned 455 unmatched-name candidates**, thirteen names have now been individually recovered in two Go batches, leaving **442 unresolved candidates in that baseline**. This is *not* a recomputed global current-tree diff and not an assertion that every remaining candidate is an exercise. Eight-Piscine indexed folder total is now **417**, pending source CI on latest commits.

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
| Go Piscine | **131** currently indexed Go exercises; **417** across all eight Piscines after 13 source-backed Go recoveries (original 403-folder reorganization remains historical) | Continue identifying official upstream omissions and distinguish historic baseline from current count |
| Imperative Go | Six parents and 17 extensions = 23 verified local projects; historical `62` planning number is not a verified named subject list | Compare exact upstream slugs before asserting any omitted subjects |
| Architecture Rust | Eight verified local project subjects; older `20` planning figure is unverified | Complete official roster reconciliation |
| Architecture Outer Branch | Four first-party verified projects (`wget`, `system-monitor`, `corewar`, `zappy`); `14` is unverified as a named count | Obtain authoritative Galaxy node roster/edges |
| Video Games | Ten verified local statement/audit pairs; ten named nodes visible in supplied Galaxy screenshot; source origin of exact local bytes not yet matched to official upstream | Locate source archive, enumerate other upstream game subjects and compare to working-tree aliases |
| All remaining paths | Existing category counts are planning estimates | Perform first-party source inventory as each path is opened |

## Project-by-project addition ledger

| Official subject slug | Official source commit and blob | Existing reconstructed path | Classification | Recovery commit | Audit and assets validated |
| --- | --- | --- | --- | --- | --- |
| `lalgebra_scalar` | See Rust Piscine restoration handoff in `AGENT.md`; reconfirm pinned source during global sweep | `00-Piscines/piscine-rust/` (see quest index) | Previously missing; restored | Refer to existing restoration history | Structure documented; full semantic provenance audit still open |
| `btreeapplypreorder` | `01-edu/public@cf255dd8`; blob `5c9f154a` | `00-Piscines/piscine-go/quest-05-linked-lists-and-trees/btreeapplypreorder` | missing-confirmed; restored | `946820d` | Original prefix protected; conventional public audit path not found |
| `btreeapplypostorder` | `01-edu/public@cf255dd8`; blob `4c5f6121` | `00-Piscines/piscine-go/quest-05-linked-lists-and-trees/btreeapplypostorder` | missing-confirmed; restored | `6726ddb` | Original prefix protected; conventional public audit path not found |
| `btreesearchitem` | `01-edu/public@cf255dd8`; blob `a364f57a` | `00-Piscines/piscine-go/quest-05-linked-lists-and-trees/btreesearchitem` | missing-confirmed; restored | `feb0ff1` | Original prefix protected; conventional public audit path not found |
| `alphacount` | `cf255dd8`; `03647742` | Go Quest 03 / alphacount | missing-confirmed; restored | `a880bd2` | Original README, no original audit directory |
| `checknumber` | `cf255dd8`; `573cb683` | Go Quest 03 / checknumber | missing-confirmed; restored | `fe94c4f` | Original README + main.go |
| `countalpha` | `cf255dd8`; `84e60060` | Go Quest 03 / countalpha | missing-confirmed; restored | `4dcb8c6` | Original README + main.go; overlaps alphacount in topic |
| `countcharacter` | `cf255dd8`; `24f5c6c9` | Go Quest 03 / countcharacter | missing-confirmed; restored | `0a77e8b` | Original README + main.go |
| `cameltosnakecase` | `cf255dd8`; `a89d85d1` | Go Quest 03 / cameltosnakecase | missing-confirmed; restored | `16c7af9` | Original README + main.go |
| `addfront` | `cf255dd8`; `93bccde8` | Go Quest 04 / addfront | missing-confirmed; restored | `d9181bb` | Original README, no original audit directory |
| `countnegative` | `cf255dd8`; `ceefe0d0` | Go Quest 04 / countnegative | missing-confirmed; restored | `a5a73a1` | Original README, no original audit directory |
| `chunk` | `cf255dd8`; `7a05a106` | Go Quest 04 / chunk | missing-confirmed; restored | `e07a9b2` | Original README + main.go |
| `digitlen` | `cf255dd8`; `f8d3acaa` | Go Quest 06 / digitlen | missing-confirmed; restored | `c84150b` | Original README + main.go |
| `canjump` | `cf255dd8`; `604d584a` | Go Quest 06 / canjump | missing-confirmed; restored | `fc349e8` | Original README + main.go; exact-step, not maximum-jump |
| *(remaining 442 baseline unmatched-name candidates)* | See pinned full-name diff JSON | — | needs source/alias classification | — | — |

## Completion gate

No path is eligible to be labeled **complete against the public official catalog** until its first-party subject roster, nested extensions, alias mappings, missing-subject recovery log, authentic audit/asset checks and CI status are reconciled to pinned versions. Existing source-preservation and structural checks remain valid within their stated limited scope, but **do not certify inventory completeness**.

**Immediate follow-up:** continue classifying the remaining 442 unmatched-name candidates from the pinned baseline, prioritizing exercises with unambiguous technical prerequisites; refresh the full diff against a new immutable feature-branch commit after batches. Verify the ten new Go source-hash CI gate and repeat for other Piscines and tracks.
