## tetris-optimizer

### Objectives

Develop a program that receives only one argument, a path to a text file which will contain a list of [tetrominoes](https://en.wikipedia.org/wiki/Tetromino) and assemble them in order to create the smallest square possible.

### Instructions

The program must :

- Compile successfully
- Assemble all of the tetrominoes in order to create the smallest square possible
- Identify each tetromino in the solution by printing them with uppercase latin letters (`A` for the first one, `B` for the second, etc)
- Expect at least one tetromino in the text file
- In case of bad format on the tetrominoes or bad file format it should print `ERROR`
- The project must be written in **Go**.
- The code must respect the [**good practices**](../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- Only the [standard go](https://golang.org/pkg/) packages are allowed

#### Example of a text File

```
#...
#...
#...
#...

....
....
..##
..##
```

- If it isn't possible to form a complete square, the program should leave spaces between the tetrominoes. For example:

```
ABB.
ABB.
A...
A...
```

## Usage

```console
$ cat -e sample.txt
...#$
...#$
...#$
...#$
$
....$
....$
....$
####$
$
.###$
...#$
....$
....$
$
....$
..##$
.##.$
....$
$
....$
.##.$
.##.$
....$
$
....$
....$
##..$
.##.$
$
##..$
.#..$
.#..$
....$
$
....$
###.$
.#..$
....$
$ go run . sample.txt | cat -e
ABBBB.$
ACCCEE$
AFFCEE$
A.FFGG$
HHHDDG$
.HDD.G$
$
```

This project will help you learn about:

- The use of algorithms
- Reading from files

---

## Reconstruction learning guide

> Editorial teaching and audit supplement only. The original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide is not a reference implementation or substitute assessment.

### Prerequisites

Complete the [Imperative Go foundation](../../01-Imperative-Go/INDEX.md), including string/byte manipulation, file I/O, recursion, two-dimensional grids and unit tests. Be comfortable with exhaustive search and recognizing states that can be pruned.

### Skills, Tech Stack & Concepts

- **Required stack:** Go, using **only standard-library packages**.
- **Task:** Parse a file containing one or more tetrominoes, strictly validate four-block shapes and separators, and pack every piece into a square with minimum side length. Unused cells are permitted and displayed as periods.
- **Algorithms:** Flood-fill or connected-component checks, coordinate normalization, backtracking, rotations/translations subject to source interpretation, pruning, bounding boxes and search-state optimization.
- **Output:** A unique uppercase letter for each input piece, assigned in input order, while preserving each piece's original cells; invalid pieces or formats produce exactly `ERROR`.

### Suggested implementation milestones

1. Separate input loading/format validation from puzzle solving; check piece dimensions, four filled cells, connectedness, separators and file boundaries.
2. Normalize each valid tetromino into relative coordinates. Define placement and overlap checks on a square board, keeping the input order and letter identity stable.
3. Start the search at the smallest square side capable of holding all four-cell pieces; backtrack over legal placements, increasing board size only if necessary.
4. Use pruning and reversible placement operations, avoiding allocations within hot loops where practical.
5. Compare against the [canonical peer audit](./audit/README.md), especially invalid inputs, exact expected period counts, the hard fixture, complete piece coverage and performance limits.

### Independent test matrix

- [ ] Each of [badexample00](./badexample00/README.md), [01](./badexample01/README.md), [02](./badexample02/README.md), [03](./badexample03/README.md), [04](./badexample04/README.md) and [badformat](./badformat/README.md) produces exactly `ERROR`.
- [ ] The four good fixtures yield **0, 9, 4 and 5** unused cells respectively; the [hard fixture](./hardexam/README.md) yields **1** unused cell, as specified by the audit.
- [ ] Every tetromino appears exactly once and retains a consistent unique letter; no overlaps or altered shapes; the result is a square.
- [ ] Input with one tetromino is handled; empty or malformed input is rejected; standard Go packages only.
- [ ] Runtime against good examples 02/03 and hardexam stays within the audited Good Practices threshold.

### Source and dependency caveats

The eleven nested `badexample*`, `badformat`, `goodexample*` and `hardexam` folders are **original assessment fixtures**, not eleven stand-alone exercises or quests. Keep their original README bytes unchanged. Historical source and audit links to `good-practices` moved when tracks were separated; the correct reconstructed guidance is in [Imperative Go Good Practices](../../01-Imperative-Go/good-practices/README.md). The statement requires a **smallest square containing all pieces**, not necessarily a completely filled square.

### Learning Resources

- [Go testing](https://go.dev/doc/tutorial/add-a-test)
- [Backtracking](https://en.wikipedia.org/wiki/Backtracking)
- [Tetromino](https://en.wikipedia.org/wiki/Tetromino)
- [Go standard library](https://pkg.go.dev/std)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Inner Ring Imperative Algorithm projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
