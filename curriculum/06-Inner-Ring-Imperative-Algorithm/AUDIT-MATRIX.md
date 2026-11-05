# Inner Ring — Source and peer-audit acceptance matrix

> **Verified original material:** Five exact original 01edu statements, five canonical audits, eleven Tetris fixture READMEs, each pinned in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json). This matrix is editorial traceability, **not an implemented solution, test execution or substitute grading contract**. Original statement and audit files remain untouched.

## Tetris Optimizer — Go constrained search

| Source contract | Original audit evidence | Independent assessment action |
| --- | --- | --- |
| One path to a file, at least one tetromino, invalid formatting reported as `ERROR` | [badexample00](./tetris-optimizer/badexample00/README.md), [01](./tetris-optimizer/badexample01/README.md), [02](./tetris-optimizer/badexample02/README.md), [03](./tetris-optimizer/badexample03/README.md), [04](./tetris-optimizer/badexample04/README.md), [badformat](./tetris-optimizer/badformat/README.md) each expect `ERROR` | Construct each source-specified example; verify exact error output and no panic |
| Pack tetrominoes into smallest square, preserving each input shape and its letter | [goodexample00](./tetris-optimizer/goodexample00/README.md), [01](./tetris-optimizer/goodexample01/README.md), [02](./tetris-optimizer/goodexample02/README.md), [03](./tetris-optimizer/goodexample03/README.md), [hardexam](./tetris-optimizer/hardexam/README.md) | Count board periods: **0, 9, 4, 5, 1** respectively; independently validate dimensions, coverage and non-overlap |
| Uppercase A/B/C assigned by input order | [Canonical audit](./tetris-optimizer/audit/README.md) checks all tetrominoes, unique characters per piece | Check each connected piece uses exactly one letter and no piece disappears |
| Only Go standard packages and reasonable performance | Audit names good examples 02, 03 and hardexam against [Good Practices](../01-Imperative-Go/good-practices/README.md) | Check imports, run bounded local performance measurements and note hardware differences |

**Original-reference caveat:** The unchanged audit points to an old relative `../../good-practices/README.md`; the working editorial link above points into the reconstructed Go track. Fixtures are exact example inputs, **not separately graded projects**. The source does not explicitly define whether changing a piece orientation is permissible; avoid inventing a rotation rule without assessor evidence.

## ATM Management System — C starter-code extension

| Requirement | Original audit acceptance case | Classification |
| --- | --- | --- |
| Unique usernames, durable registration | Register Marcus; reject duplicate Alice; verify stored credentials, unique names and successful login | **Mandatory** |
| Existing account ownership, updating only country/phone | Alice creates two accounts; nonexistent selection must error; update each allowed field; verify storage | **Mandatory** |
| Account detail with interest by account type | Savings, fixed01, fixed02, fixed03, current interest rules and audit examples | **Mandatory** |
| Deposit and withdrawal | Fixed accounts reject both; savings/current permit normal transactions; reject overdrafts, persist balance | **Mandatory** |
| Delete account and transfer ownership | Remove three existing accounts; reject missing ID; transfer remaining account Alice→Michel, update storage | **Mandatory** |
| Instant transfer notice, TUI, password encryption, relational DB/SQLite and extra features | Listed under original audit **Bonus** section | **Optional bonus** |

**Audit arithmetic cross-check:** The original audit's example balance is `1001.20`. Using the source-stated annual rates, the examples correspond to:

| Type | Calculation | Audit amount | Date or interval |
| --- | --- | --- | --- |
| `savings` / audit `saving` | `1001.20 × 0.07 ÷ 12 = 5.840333...` | **$5.84** | Monthly, on deposit day |
| `fixed01` | `1001.20 × 0.04 × 1 = 40.048` | **$40.05** | 1-year maturity |
| `fixed02` | `1001.20 × 0.05 × 2 = 100.12` | **$100.12** | 2-year maturity |
| `fixed03` | `1001.20 × 0.08 × 3 = 240.288` | **$240.29** | 3-year maturity |

The source says **`savings`**, while the audit test supplies **`saving`**. This is a genuine naming conflict: document it; don't change the original or assume one spelling will be accepted universally. The formula's simple-rate interpretation matches these *particular* audit examples, but the complete date/compounding convention is not otherwise specified. The C starter files were inspected as a [bounded ZIP archive](./ATM-STARTER-MANIFEST.json); no compile or transaction execution occurred.

## Push Swap — two-stack instruction language

| Requirement | Canonical audit evidence | Classification |
| --- | --- | --- |
| Two executables `checker`, `push-swap`; no args/fully sorted input generates nothing | Original no-argument and `0 1 2 3 4 5` tests | Mandatory |
| Non-integer/duplicate input is `Error\n` on **stderr** | `0 one 2 3`, `1 2 2 3` | Mandatory |
| Eleven legal operations and newline-delimited instructions | Multiple original stack transitions and checker `OK/KO` examples | Mandatory |
| Correct checker requires sorted stack `a` **and empty `b`** | Original statement's two-part terminal condition | Mandatory |
| Small-sample move efficiency | `2 1 3 6 5 8`: **fewer than 9** instructions; each random 5-number case: **fewer than 12** | Functional audit |
| 100 random numbers under 700 operations | Original **General**, prefixed `+`, not under Functional | Bonus/general performance assessment |

The source asks for a minimum instruction count but does not provide a universal single optimal sequence. Verify correctness through the student's independent checker and an external reference model; a sample `OK` alone does not prove the checker is independent or correct.

## My LS 1 — Unix filesystem semantics

| Mandatory feature | Original audit comparisons |
| --- | --- |
| Go implementation; **no `os/exec`**; exact allowed-package list | Source and opening audit questions |
| Flags `-l`, `-R`, `-a`, `-r`, `-t` and combinations | Standalone flag tests plus `-la`, `-l -t`, `-lRr`, `-alRrt` |
| Default and explicit files/directories | `ls` and reconstructed executable must show matching entries and ordering |
| Long listing | Exact comparison against native `ls -l`; `/usr/bin` and `/dev` test symlink/permission details |
| Special paths, multiple slashes, hyphen name | Repeated `///`, symlink-to-file and symlink-to-directory, with/without trailing `/` |

**General/bonus** covers colors, additional flags and a specific speed challenge. Host system `ls` implementation, locale and filesystem are environmental dependencies; record them in a real assessment. The original excludes ACL permission markers for one `/dev` check.

## Net Cat — Go TCP multi-client chat

| Mandatory feature | Original peer-audit scenario |
| --- | --- |
| TCP server on default **8989**, explicit port, usage on too many args | `./TCPChat`, `./TCPChat 2525`, `./TCPChat 2525 localhost` |
| Linux logo greeting, mandatory nonempty name | Two-client welcome and signup |
| Broadcast timestamped, named messages and no empty messages | Two/three-client send/receive, example `[timestamp][name]:message` |
| Complete previous chat history for late arrivals | Existing user sends messages, a second user joins |
| Join/leave notice and stable remaining connections | Three/four-client disconnect scenarios |
| Concurrency and resource restrictions | Goroutines plus channels/mutexes, maximum ten clients, source-listed Go import allowlist |

The original audit also tests different computers on the same permitted network. Extra NetCat flags, multi-room chat, nickname changes, persisted logs and optional `gocui` TUI appear under **Bonus** and must not become mandatory. Generic TCP/UDP descriptions explain NetCat, while this project specifically builds a **TCP** chat server.

## Open semantic and project-count questions

1. There is **no verified official Galaxy node-and-edge export** for this track in the available source materials; do not certify quest ordering as official. See [GALAXY-PLACEMENT-REVIEW.md](./GALAXY-PLACEMENT-REVIEW.md).
2. Confirm whether the evaluator expects `saving`, `savings` or both, and whether any interest date convention exists beyond the original numeric examples.
3. Confirm Tetris orientation rules only with authoritative evaluator evidence; a guide suggestion is not an extra source requirement.
4. No actual compiled learner solutions, benchmark outputs or full runtime peer audits have been executed as part of this **documentation** reconstruction.
