## sqrt

### Instructions

Write a function that returns the square root of the `int` passed as parameter, if that square root is a whole number. Otherwise it returns `0`.

### Expected function

```go
func Sqrt(nb int) int {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import (
	"fmt"
	"piscine"
)

func main() {
	fmt.Println(piscine.Sqrt(4))
	fmt.Println(piscine.Sqrt(3))
}
```

And its output :

```console
$ go run .
2
0
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** Perfect squares, integer roots, divisibility and comparisons, avoiding floating-point approximation and safe bounded search.
- **Prerequisites:** Integer multiplication, loops, comparisons and mathematical boundary cases.
- **Expected learning outcomes:** Return the exact integer square root only for perfect squares and otherwise return 0.
- **Validation and edge cases:** Check 0, 1, the provided 4 and 3, negative inputs and large integer values; consider overflow when comparing candidate squares.

## Learning Resources

- [Go specification — Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [math.Sqrt reference (comparison only)](https://pkg.go.dev/math#Sqrt)
- [Go by Example — For](https://gobyexample.com/for)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
