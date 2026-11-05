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

Original-source, audit, fixture and guide CI gates have passed. Live resource URLs and the [official ATM starter archive](https://assets.01-edu.org/atm-system/atm-system.zip) are now checked; see the dated verification section below. Review authoritative Galaxy to reconcile the old **22** planning count with five actual original parent projects and eleven original Tetris fixture READMEs. Source-preserving curriculum documentation is not the learner implementation.

## Implemented integrity gates and confirmed CI — 2026-11-05

- **Validation scripts:** `scripts/validate_inner_ring.py` (commit `e853c10`) checks exact parent project and Tetris fixture rosters, Git blob SHA of five original statements and five original audits, all eleven fixture READMEs, single editorial boundary, six required guide headings and editorial/navigation local links.
- **Regression tests:** `scripts/test_inner_ring_validators.py` (commit `5ac3dd7`) contains **eleven** synthetic tests covering original statement/audit mutation, guide loss, guide heading/link errors, fixture tampering/missing files, invented subject names and permissible editorial edits. These and source validation are run in the `.github/workflows/validate-curriculum.yml` workflow (commit `59bc81d`).
- **Actual GitHub Actions evidence:** [Run 41981094207](https://github.com/Vict1111-code/learning-platform/actions/runs/41981094207) completed **successfully**. The job logs report **11 regression tests passed** and **Inner Ring source gate: 5 projects, 5 audits, 11 fixtures; 0 errors, 11 historical-link warnings**. Piscine strict validation also reports **0 broken local links and 0 warnings**.
- **Historical-link warnings:** These relate to unchanged original source/peer-audit references to `../good-practices/README.md` or `../../good-practices/README.md` after reconstruction moved the Good Practices project into the Imperative Go track. They are **not** errors in new editorial links. Original instructions and audits remain pinned and unmodified.
- **Other validation limitations:** No executable solutions to the five projects have been built or tested. The external [ATM C starter archive](https://assets.01-edu.org/atm-system/atm-system.zip) has not been downloaded/validated in this batch, and full external URL reachability and official Galaxy placement are still pending. Nested Tetris fixture READMEs remain exact original material, not editable learning guides.

**Current status:** Five out of five verified parent subject guides enriched, with all official README/audit and fixture blobs source-protected, and a confirmed successful CI run. The historical count **22** remains a planning estimate, not an authoritative independent-project count.


## Live learning-resource and ATM starter verification — 2026-11-05

The [network-enabled audit run 41982026770](https://github.com/Vict1111-code/learning-platform/actions/runs/41982026770) completed **successfully**: **27 normalized unique URLs, 27 reachable, zero HTTP failures**. It covers external references in the five preserved subject instructions, their original peer audits and their five editorial guides. It retained a detailed JSON evidence artifact, `inner-ring-resource-audit` (ID `13393903779`, 30-day retention).

The first [live audit 41981884979](https://github.com/Vict1111-code/learning-platform/actions/runs/41981884979) recorded 28 URLs (25 reachable, 3 HTTP errors). Diagnosis: the original optional GitHub `gocui` link was duplicated by a trailing bare `?` and a GitHub HTTP `416` HEAD response needed a ranged GET retry. Both URL normalizations were fixed in the **auditor**, without rewriting original source (commit `43e00ba`). The third error was an editorial C-language URL returning HTTP `403`; the ATM learning supplement now references the GNU C manual (commit `33ac848`). Two regression scenarios cover the punctuation and HTTP fallback (commit `a4e8d29`). Both [updated curriculum CI 41982064347](https://github.com/Vict1111-code/learning-platform/actions/runs/41982064347) and [updated network audit 41982064205](https://github.com/Vict1111-code/learning-platform/actions/runs/41982064205) completed **successfully**.

### Original ATM C starter archive

The [official archive](https://assets.01-edu.org/atm-system/atm-system.zip) was downloaded on an isolated GitHub-hosted runner **as data only** and checked via ZIP central directory and CRC, with a bounded 40 MiB download and decompression limits. Its verified properties are pinned in [ATM-STARTER-MANIFEST.json](./ATM-STARTER-MANIFEST.json):

| Property | Verified value |
| --- | --- |
| Download size | **4,992 bytes** |
| ZIP entries | **10** |
| ZIP CRC/content verification | **Passed** |
| Unsafe paths or symlinks flagged | **None** |
| SHA-256 | `b07495e7541d58b652dc6d404b1bd7b6314bacd72f645a9a5cbfe3d03f0fd07c` |
| Required starter files present | `Makefile`, `data/users.txt`, `data/records.txt`, `src/main.c`, `src/auth.c`, `src/header.h`, `src/system.c` |

**Scope limit:** ZIP integrity means the downloaded archive parses and its CRC data check passed. No source code was compiled or executed, credentials tested, transactions processed, original scores reproduced, or binary safety certified. An observed SHA-256 is a dated fingerprint, not upstream release-signature verification.

### Reproducible validation

Added `scripts/audit_inner_ring_resources.py` for source/editorial URL inventory and optional HTTP+ZIP verification; `scripts/test_inner_ring_resources.py` for seven synthetic regressions (including 416 fallback and bare `?` cleanup); `.github/workflows/audit-inner-ring-resources.yml` to run the live checks and retain JSON evidence; and offline resource checks/regressions to `.github/workflows/validate-curriculum.yml`. Historical original statement and audit Git hashes remain unchanged.

**Remaining acceptance:** Authoritatively reconcile original Galaxy unlock order and the historical **22** planning count against **five** verified independent parent projects and **eleven** Tetris fixture READMEs. Peer-audit semantic review can additionally confirm ATM's `saving` versus `savings` mismatch and edge cases. The final review does not create or certify actual learner solutions.

## Full semantic peer-audit traceability and Galaxy evidence review — 2026-11-05

**New requirement-level review:** [AUDIT-MATRIX.md](./AUDIT-MATRIX.md) cross-references all **five** original project statements to their canonical peer-audit tests. It distinguishes mandatory function, general/performance goals and explicitly named bonuses; enumerates the six bad and five good/hard Tetris fixtures (all preserved), the Push Swap checker/error semantics and efficiency thresholds, My LS flag/path/symlink cases, and Net Cat's TCP/concurrency/history requirements.

**ATM arithmetic verified against original numerical examples:** On audit balance `1001.20`, the source annual rates produce monthly savings interest `1001.20 × .07 / 12 = 5.840333...` → **5.84**, and simple fixed-account interest `1001.20 × .04 × 1 = 40.048` → **40.05**, `1001.20 × .05 × 2 = 100.12`, `1001.20 × .08 × 3 = 240.288` → **240.29**. This validates the stated audit *examples*, **not** every possible date/compounding requirement. The unchanged `savings` (source) versus `saving` (audit) mismatch still needs assessor interpretation.

**Galaxy placement:** [GALAXY-PLACEMENT-REVIEW.md](./GALAXY-PLACEMENT-REVIEW.md) records an evidence hierarchy. Official `01-edu/public` supplies the **five** original parent subject and audit pairs plus **eleven** Tetris fixture documents but does not, in these files, supply a machine-readable official Galaxy node/edge graph. A separate **community-maintained** 01edu project catalog (listed in that review) corroborates the five names but cannot validate exact unlock edges or the historical **22** estimate. No six or seventeen imaginary projects have been created to force a count.

**Additional quality gate:** Both new track documents are required by `scripts/validate_inner_ring.py` (commit `c16803b`), and `scripts/test_inner_ring_validators.py` now has **13** synthetic tests, including absent-matrix and broken-Galaxy-review-link failures (commits `36e34a6`, `2e0cbbe`). The existing curriculum workflow executes this gate. The [CI run 41983147240](https://github.com/Vict1111-code/learning-platform/actions/runs/41983147240) reported successful Inner Ring source, regression, resource-inspector and offline-link steps during job execution; record overall conclusion separately.

**Remaining:** Obtain an authoritative official Galaxy export with named project paths and actual node relationships. Without it, the editorial quest progression remains clearly provisional. Documentation/source checks and URL/archive checks are done, but no learner projects or full runtime peer audits have been executed.

