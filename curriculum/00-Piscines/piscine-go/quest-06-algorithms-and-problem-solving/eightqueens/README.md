## eightqueens

### Instructions

Write a function that prints the solutions to the [eight queens puzzle](https://en.wikipedia.org/wiki/Eight_queens_puzzle).

Recursivity must be used to solve this problem.

It should print something like this :

```console
$ go run .
15863724
16837425
17468253
...
```

Each solution will be on a single line.
The index of the placement of a queen starts at 1.
It reads from left to right and each digit is the position for each column.
The solutions will be printed in ascending order.

### Expected function

```go
package piscine

func EightQueens() {

}
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Advanced (editorial classification).
- **Tech stack:** Go toolchain, terminal and source-permitted packages.
- **Skills and concepts:** Recursive backtracking, search-space pruning, row/column/diagonal conflicts and deterministic ordered output.
- **Prerequisites:** Recursive functions, arrays or slices, loops, indexing and constraint checking.
- **Expected learning outcomes:** Print all valid eight-queens placements, one per line, using one-based position digits in ascending order as instructed.
- **Validation and edge cases:** Validate distinct nonattacking placements, ascending solution order and the required recursive approach.

## Learning Resources

- [Eight queens puzzle](https://en.wikipedia.org/wiki/Eight_queens_puzzle)
- [Go recursion example](https://gobyexample.com/recursion)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
