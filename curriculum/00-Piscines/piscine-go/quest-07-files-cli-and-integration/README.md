# Quest 07 — Files, CLI and Integration

**Recommended order:** defined by prerequisites, not alphabetical folder names; this is an editorial reconstruction, not the official 01edu unlock order.

## Prerequisites

Go functions, strings, slices, iteration, structs, pointers, program arguments, file I/O and error handling. Complete foundational and string/slice quests before this integration quest.

## Learning objectives

Build progressively from argument parsing to filesystem utilities; manage stdout, stdin, errors and multi-file workflows; diagnose Go compile errors in a supplied program.

## Recommended exercise sequence

1. [`printparams`](./printparams/README.md) — Read and display CLI arguments in source order
2. [`revparams`](./revparams/README.md) — Traverse CLI arguments backwards
3. [`sortparams`](./sortparams/README.md) — Sort argument strings in ASCII order
4. [`concatparams`](./concatparams/README.md) — Join a string slice with newline separators
5. [`displayfile`](./displayfile/README.md) — Validate exactly one filename and display its contents
6. [`cat`](./cat/README.md) — Read multiple files and handle standard input
7. [`ztail`](./ztail/README.md) — Process byte suffixes, multiple files and exit statuses
8. [`fixthemain`](./fixthemain/README.md) — Integrate compiler-guided debugging, types and pointers

## Source-level cautions

- `displayfile` is scheduled before `cat` because it introduces single-file access and argument validation before stdin/multiple-file handling.
- `cat` example text contains inconsistent spelling and error capitalization; preserve the supplied statements rather than silently normalizing them.
- `ztail` example byte-count/output details require verification against official audit behavior. The task explicitly requires processing all files and a nonzero exit status when errors occur.
- `fixthemain` is a debugging/consolidation task and depends more on structs, pointers and control flow than on filesystem I/O.
- `comcheck` and `doop` currently reside in Quest 06, but are conceptually related to this CLI quest. Moving them requires a link-preserving structural review.

## Completion criteria

- [ ] Preserve function signatures, required output and any explicit package restrictions.
- [ ] Test no/one/multiple arguments and quoted strings.
- [ ] Test valid, missing and multiple filenames where applicable.
- [ ] Verify stdout, stderr, file ordering and exit statuses where specified.
- [ ] Explain errors and decisions without copying solutions.

## Learning resources

- [Go by Example — Command-line Arguments](https://gobyexample.com/command-line-arguments)
- [Go by Example — Reading Files](https://gobyexample.com/reading-files)
- [Go os package](https://pkg.go.dev/os)
- [Go io package](https://pkg.go.dev/io)
- [Go specification — Functions](https://go.dev/ref/spec#Function_declarations)
