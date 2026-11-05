# Inner Ring (Imperative ↔ Algorithm) — Progressive curriculum

> Five verified parent project statements, five canonical peer audits and eleven original **Tetris assessment fixtures**. This is editorial progression, **not** authenticated Galaxy unlock metadata. The earlier planning count of **22** is unresolved; do not fabricate six further independent subjects.

## Entry prerequisites

Go imperative programming, parsing and file I/O, basic collections, error handling, unit tests and algorithmic complexity. [ATM Management System](./atm-management-system/README.md) deliberately changes languages to **C** and requires working with an original starter codebase.

## Quest 01 — Systems and concurrency

1. [My LS 1](./my-ls-1/README.md) — filesystem metadata, Unix flags (`-l`, `-R`, `-a`, `-r`, `-t`), sorting and symlinks in Go. `os/exec` forbidden; match `ls -l` output.
2. [Net Cat](./net-cat/README.md) — multi-client **TCP** chat in Go, goroutines, mutexes/channels, history replay, ten-client cap and exact message formatting.

These two are technically complementary; neither source explicitly requires completing the other. My LS is placed first as an easier systems interface before concurrency.

## Quest 02 — Data-structure algorithms

3. [Push Swap](./push-swap/README.md) — two stacks, eleven prescribed operations, minimum-instruction sorting and independent checker. Invalid/duplicate integers print `Error` on stderr; original audit tests 5-element instruction budgets and 100-element bonus performance.

## Quest 03 — Constraint search

4. [Tetris Optimizer](./tetris-optimizer/README.md) — Go standard library, tetromino validation, recursive search and minimum-square packing. Review the [five invalid test examples](./tetris-optimizer/badexample00/README.md), [invalid format](./tetris-optimizer/badformat/README.md), [four valid examples](./tetris-optimizer/goodexample00/README.md) and [hard fixture](./tetris-optimizer/hardexam/README.md). The eleven nested documents are **fixture inputs**, not eleven courses.

## Quest 04 — Cross-language code maintenance

5. [ATM Management System](./atm-management-system/README.md) — **C**, supplied starter application, account ownership, persistent flat files, interest calculations, withdrawal rules, transaction recording and transfer ownership. A relational database and instant interprocess notifications are bonuses.

ATM is last here because it combines C, file persistence, state transitions and access control. Its original statement does **not** mandate completing any of the four Go projects first.

## Source-aware order and acceptance

The five original projects have no source-explicit linear prerequisite chain among themselves; this order is an editorial learning sequence. See [PREREQUISITES.md](./PREREQUISITES.md) to distinguish technical skills from official prerequisites; [AUDIT-MATRIX.md](./AUDIT-MATRIX.md) maps every source project to its original peer-audit checks, and [GALAXY-PLACEMENT-REVIEW.md](./GALAXY-PLACEMENT-REVIEW.md) records the unresolved official unlock order.

- [x] Verify five official source/audit pairs and eleven original Tetris fixtures.
- [x] Enrich five parents with the same six guide sections as prior curriculum tracks while retaining original source text.
- [x] Pin all official Git blob SHA references in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json).
- [ ] Verify full automated source/structure/fixture CI gate and check actual GitHub Actions result.
- [ ] Audit all current external links and supplied ATM ZIP archive without rewriting original instructions.
- [ ] Reconcile earlier **22** planned count with a named official Galaxy node list; a nested Tetris test fixture is not an independent project.

Read [VALIDATION.md](./VALIDATION.md) for source-audit caveats and [curriculum agent handoff](../AGENT.md) before making new commits.
