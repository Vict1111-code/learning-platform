# Inner Ring — Source and audit validation log

**Updated:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Scope:** Five main subjects, five canonical audits and eleven Tetris example/invalid-format fixture READMEs.

## Source verification

Verified the original parent README and canonical audit Git blob hashes directly against `01-edu/public@master` for all **five** subjects (**10/10**). The eleven preserved nested Tetris fixture README hashes also match upstream **11/11**. Each of the five newly enriched parent READMEs was re-read and its original prefix directly compared with official source text: **5/5 exact matches**, with exactly one reconstruction guide and all six mandatory sections.

| Parent project | Official README blob | Official audit blob |
| --- | --- | --- |
| Tetris Optimizer | `6671dbac299b64f1494698570728814a03653708` | `fd585193236a4ed32ee5416975b079a3c58ea7e7` |
| ATM Management System | `8e52be526548e3ed5ba45ae380d57c4cf217cc28` | `0d5009e0fcfb84f9c2c559b11e74277a897f8675` |
| Push Swap | `fe38de3f7e2e4e143c59d669da6cdf11520b4001` | `3ddac88894ecf1c6bc033201020740d8d2a28de6` |
| My LS 1 | `9d54d012da279c3c1060369ccc8692bf9cbf270f` | `b420cc000c2aa5cc12208d1f4f2b1415e202dcb7` |
| Net Cat | `cef9eff88a8d6f36f38c6f18bd06e58cb994162b` | `92892397dbdf7d48227306cced739438ac6ce0b2` |

All original fixture blob IDs are recorded in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json); these **11 fixture READMEs must not be rewritten or counted as 11 additional independently graded project specifications**.

## Source-specific audit findings

- Tetris: invalid-format/invalid-shape `ERROR`, valid output unused-cell requirements **0, 9, 4, 5, 1**, upper-case piece identities, backtracking/square minimality and original Good Practices performance limits.
- ATM: Source offers **C** starter ZIP and flat file records. Account CRUD, interest, transactions, owner transfer mandatory; user-name uniqueness and transfer authorization are essential. Source uses `savings` but an audit example spells `saving`. Bonuses should stay separate from mandatory requirements.
- Push Swap: 11 stack operations, two command-line programs, `Error` stderr for invalid integer or duplicate, `OK/KO` checker, 5-element sub-12 instruction tests and optional 100-element sub-700 target.
- My LS: Go with source-specific import allowlist; `os/exec` forbidden; `ls -l` must match system output. Audit tests recursion, combined flags, symlink slash interpretation, order and repeated path separators.
- Net Cat: TCP chat, default 8989, 10-client cap, Linux welcome banner, timestamped messages, history replay, join/leave notices, goroutines plus channels/mutexes and source-specific import allowlist.

## Still pending

Run and verify CI source/audit/fixture hashes, local links and editorial coverage. Verify external learning URLs and [original ATM starter archive](https://assets.01-edu.org/atm-system/atm-system.zip) metadata/contents without running untrusted binaries. Review authoritative Galaxy to reconcile the old **22** planning count with five actual original parent projects and eleven original Tetris fixture READMEs. Source-preserving curriculum documentation is not the learner implementation.

## Implemented integrity gates and confirmed CI — 2026-11-05

- **Validation scripts:** `scripts/validate_inner_ring.py` (commit `e853c10`) checks exact parent project and Tetris fixture rosters, Git blob SHA of five original statements and five original audits, all eleven fixture READMEs, single editorial boundary, six required guide headings and editorial/navigation local links.
- **Regression tests:** `scripts/test_inner_ring_validators.py` (commit `5ac3dd7`) contains **eleven** synthetic tests covering original statement/audit mutation, guide loss, guide heading/link errors, fixture tampering/missing files, invented subject names and permissible editorial edits. These and source validation are run in the `.github/workflows/validate-curriculum.yml` workflow (commit `59bc81d`).
- **Actual GitHub Actions evidence:** [Run 41981094207](https://github.com/Vict1111-code/learning-platform/actions/runs/41981094207) completed **successfully**. The job logs report **11 regression tests passed** and **Inner Ring source gate: 5 projects, 5 audits, 11 fixtures; 0 errors, 11 historical-link warnings**. Piscine strict validation also reports **0 broken local links and 0 warnings**.
- **Historical-link warnings:** These relate to unchanged original source/peer-audit references to `../good-practices/README.md` or `../../good-practices/README.md` after reconstruction moved the Good Practices project into the Imperative Go track. They are **not** errors in new editorial links. Original instructions and audits remain pinned and unmodified.
- **Other validation limitations:** No executable solutions to the five projects have been built or tested. The external [ATM C starter archive](https://assets.01-edu.org/atm-system/atm-system.zip) has not been downloaded/validated in this batch, and full external URL reachability and official Galaxy placement are still pending. Nested Tetris fixture READMEs remain exact original material, not editable learning guides.

**Current status:** Five out of five verified parent subject guides enriched, with all official README/audit and fixture blobs source-protected, and a confirmed successful CI run. The historical count **22** remains a planning estimate, not an authoritative independent-project count.

