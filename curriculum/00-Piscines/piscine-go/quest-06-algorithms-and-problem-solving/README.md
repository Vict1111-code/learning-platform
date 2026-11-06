# Quest 06 — Algorithms and Problem Solving

**Sequence status:** editorial and prerequisite-based, not the official 01edu unlock order.

## Prerequisites

Understand integer arithmetic, loops, strings, pointers, recursion, slices and command-line arguments from earlier quests.

## Learning objectives

Represent and convert numbers between bases; reason about iterative sequences, bitwise operations and recursive backtracking; integrate pointers and input validation.

## Recommended exercise sequence

1. [`printnbrbase`](./printnbrbase/README.md) — Validate bases and print signed numbers
2. [`atoibase`](./atoibase/README.md) — Parse unsigned values in a custom base
3. [`convertbase`](./convertbase/README.md) — Combine radix parsing and conversion
4. [`digitlen`](./digitlen/README.md) — Count digits under base 2–36
5. [`collatzcountdown`](./collatzcountdown/README.md) — Iterate a mathematical sequence and count steps
6. [`activebits`](./activebits/README.md) — Inspect bits and count set positions
7. [`canjump`](./canjump/README.md) — Check deterministic exact-step reachability
8. [`enigma`](./enigma/README.md) — Reinforce nested pointer operations
9. [`comcheck`](./comcheck/README.md) — Match exact command-line arguments
10. [`doop`](./doop/README.md) — Handle CLI arithmetic, invalid input and overflow
11. [`eightqueens`](./eightqueens/README.md) — Solve a recursive backtracking capstone

## Placement and specification notes

- enigma primarily reinforces pointer skills from Quest 02; comcheck and doop are CLI-oriented and conceptually align with Quest 07. Their physical placement should be revisited during the later cross-quest link-preserving move audit.
- eightqueens explicitly requires recursion and ascending output.
- atoibase excludes negative-number testing; convertbase guarantees valid bases and no negative numbers.
- activebits does not specify handling for negative integers, so do not label an editorial assumption as an official requirement.

## Completion criteria

- [ ] Preserve signatures and output contracts.
- [ ] Independently validate stated edge cases and explain complexity.
- [ ] Test integer/base conversion and special invalid inputs.
- [ ] Verify recursive eight-queens output and solution order.
- [ ] Check any original audit criteria before advancing.

## Resources

- [Go arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [Go recursion](https://gobyexample.com/recursion)
- [Go pointers](https://go.dev/tour/moretypes/1)
- [Command-line arguments](https://gobyexample.com/command-line-arguments)
- [Eight queens puzzle](https://en.wikipedia.org/wiki/Eight_queens_puzzle)
