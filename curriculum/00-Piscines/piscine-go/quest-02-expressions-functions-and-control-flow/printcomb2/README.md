## printcomb2

### Instructions

Write a function that prints in ascending order and on a single line: all possible combinations of two different two-digit numbers.

These combinations are separated by a comma and a space.

### Expected function

```go
func PrintComb2() {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import "piscine"

func main() {
	piscine.PrintComb2()
}
```

This is the incomplete output :

```console
$ go run . | cat -e
00 01, 00 02, 00 03, ..., 00 98, 00 99, 01 02, 01 03, ..., 97 98, 97 99, 98 99$
$
```

### Notions

- [01-edu/z01](https://github.com/01-edu/z01)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, and source-permitted character output library.
- **Skills and concepts:** Two-digit formatting with leading zeros, pairwise comparisons, nested iteration and strict ordered pairing.
- **Prerequisites:** `printcomb`, integer comparisons, loops, characters and string/output formatting.
- **Expected learning outcomes:** Print all ordered pairs of distinct two-digit numbers where the first is smaller, beginning `00 01` and ending `98 99`.
- **Validation and edge cases:** Verify zero padding, no duplicated/reversed pairs, the first/last pair and exact comma-space separators.

## Learning Resources

- [Go by Example — For loops](https://gobyexample.com/for)
- [Go specification — Comparison operators](https://go.dev/ref/spec#Comparison_operators)
- [01edu z01 character output](https://github.com/01-edu/z01)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
