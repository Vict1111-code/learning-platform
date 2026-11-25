## sudoku

### Instructions

- Create a program that resolves a sudoku.

- A valid sudoku has only one possible solution.

Make sure you submit all the necessary files to run the program.

### Usage

#### Example 1:

Example of output for a valid sudoku :

```console
$ go run . ".96.4...1" "1...6...4" "5.481.39." "..795..43" ".3..8...." "4.5.23.18" ".1.63..59" ".59.7.83." "..359...7" | cat -e
3 9 6 2 4 5 7 8 1$
1 7 8 3 6 9 5 2 4$
5 2 4 8 1 7 3 9 6$
2 8 7 9 5 1 6 4 3$
9 3 1 4 8 6 2 7 5$
4 6 5 7 2 3 9 1 8$
7 1 2 6 3 8 4 5 9$
6 5 9 1 7 4 8 3 2$
8 4 3 5 9 2 1 6 7$
$
```

#### Example 2:

Examples of expected outputs for invalid inputs or sudokus :

```console
$ go run . 1 2 3 4 | cat -e
Error$
$ go run . | cat -e
Error$
$ go run . ".96.4...1" "1...6.1.4" "5.481.39." "..795..43" ".3..8...." "4.5.23.18" ".1.63..59" ".59.7.83." "..359...7" | cat -e
Error$
$
```

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

Go Piscine Quests 03–06: command-line arguments, strings/runes, 2D slices, recursion and backtracking.

### Skills, Tech Stack & Concepts

Go, `os.Args` validation, 9×9 grid modelling, row/column/3×3-box constraint checks, recursive backtracking, uniqueness detection (count solutions, stop at two), exact output (`cat -e` shows `$` line ends) and `Error` handling.

### Suggested implementation milestones

1. Validate input: exactly 9 arguments, each 9 characters of `1`–`9` or `.`; otherwise print `Error`.
2. Reject grids whose given digits already conflict.
3. Implement a backtracking solver over empty cells.
4. Count solutions and stop after the second; print `Error` unless exactly one exists.
5. Print the solved grid with single spaces between digits and a newline per row.

### Independent test matrix

- [ ] The statement's valid example prints the exact grid.
- [ ] Wrong argument count, wrong length, invalid characters → `Error`.
- [ ] Conflicting givens (duplicate in a row/column/box) → `Error`.
- [ ] Grids with multiple solutions (e.g. nearly empty) → `Error`.
- [ ] A hard puzzle finishes in reasonable time.

### Source and dependency caveats

"A valid sudoku has only one possible solution" makes uniqueness part of the contract: a solver that returns the first solution is not enough.

### Learning Resources

- [Backtracking (Wikipedia)](https://en.wikipedia.org/wiki/Backtracking)
- [Sudoku solving algorithms (Wikipedia)](https://en.wikipedia.org/wiki/Sudoku_solving_algorithms)
- [Go `os` package](https://pkg.go.dev/os)
- [Original audit](./audit/README.md)
