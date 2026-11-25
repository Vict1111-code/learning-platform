# Inner Ring — Evidence-tiered prerequisites

> Editorial recommendations, not confirmed Galaxy unlock dependencies. Five independently sourced parent subjects currently exist.

| Project | Prior preparation | Evidence |
| --- | --- | --- |
| [My LS 1](./my-ls-1/README.md) | [Imperative Go](../01-Imperative-Go/INDEX.md), filesystem paths, metadata, flags and sorting; [AdminSys Linux](../05-AdminSys/INDEX.md) useful | **Technical preparation**, no named project required by original |
| [Net Cat](./net-cat/README.md) | Go TCP sockets, concurrency, buffered input and thread safety | **Technical preparation**, no explicit My LS prerequisite |
| [Push Swap](./push-swap/README.md) | Stack structures, integer parsing, deterministic state transitions and sorting | **Technical preparation**, no explicit Net Cat prerequisite |
| [Tetris Optimizer](./tetris-optimizer/README.md) | Go file handling, grids, recursive backtracking and pruning | **Technical preparation**; eleven nested input README fixtures, not prerequisites |
| [ATM Management System](./atm-management-system/README.md) | C syntax, pointers, file persistence, Make, data integrity | **Source-required C starter application**, not a dependency on all preceding Go projects |

### Critical instruction and audit differences

- **Tetris:** The source mandates Go standard packages and printing `ERROR` for malformed tetrominoes. Audit checks **0/9/4/5/1** empty cells on four valid plus one hard input, and provided invalid fixtures. The eleven nested README files are source-specific fixture data, not stand-alone graded projects.
- **ATM:** The mandatory **C** starter archive is separate from the Go projects. The source calls the interest-bearing account `savings`, while an original audit example says `saving`; preserve both and document the discrepancy, rather than changing either historical text. Database, password encryption and instant transfer notifications are bonus.
- **My LS:** The Go import allowlist is narrower than all standard packages; `os/exec` expressly forbidden. The host `ls` provides a comparison baseline, subject to local Unix environment differences.
- **Net Cat:** TCP group chat is required, despite the introductory description of NetCat's generic TCP/UDP capabilities. Supports ten concurrent clients; timestamps and sender identity required.
- **Push Swap:** Required checker and operation emitter have distinct stdin/stdout contracts; invalid input emits exactly `Error` to stderr. Performance audit distinguishes core and bonus objectives.

### Remaining evidence

Current directory: **five** verified parent projects plus **eleven** canonical Tetris fixtures. Older estimated count **22** has not been established as a list of original Galaxy exercises. Do not invent the remaining six or mislabel fixture inputs as quests.
