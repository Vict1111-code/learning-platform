## printcomb

### Instructions

Write a function that prints, in ascending order and on a single line: all **unique** combinations of three different digits so that, the first digit is lower than the second, and the second is lower than the third.

These combinations are separated by a comma and a space.

### Expected function

```go
func PrintComb() {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import "piscine"

func main() {
	piscine.PrintComb()
}
```

This is the incomplete output :

```console
$ go run . | cat -e
012, 013, 014, 015, 016, 017, 018, 019, 023, ..., 689, 789$
$
```

- `000` or `999` are not valid combinations because the digits are not different.

- `987` should not be shown because the first digit is not less than the second.

### Notions

- [01-edu/z01](https://github.com/01-edu/z01)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, and source-permitted character output library.
- **Skills and concepts:** Three nested digit choices, strict ascending inequalities, uniqueness and comma/space formatting.
- **Prerequisites:** `printdigits`, loops, digit characters and conditional logic.
- **Expected learning outcomes:** Print every strictly increasing three-digit combination in ascending order with exact separators and no trailing comma.
- **Validation and edge cases:** Check first `012`, last `789`, uniqueness, ascending order and the absence of invalid repeated-digit patterns.

## Learning Resources

- [Go by Example — For loops](https://gobyexample.com/for)
- [Go specification — Comparison operators](https://go.dev/ref/spec#Comparison_operators)
- [01edu z01 character output](https://github.com/01-edu/z01)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
