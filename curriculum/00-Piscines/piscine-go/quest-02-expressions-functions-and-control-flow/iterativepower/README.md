## iterativepower

### Instructions

Write an **iterative** function that returns the value of `nb` to the power of `power`.

Negative powers will return `0`. Overflows do **not** have to be dealt with.

### Expected function

```go
func IterativePower(nb int, power int) int {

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
	fmt.Println(piscine.IterativePower(4, 3))
}
```

And its output :

```console
$ go run .
64
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** Exponentiation by repeated multiplication, iteration, zero exponent, zero base and negative-exponent handling.
- **Prerequisites:** `iterativefactorial`, loops, integer multiplication, `if` statements and function parameters.
- **Expected learning outcomes:** Return `nb` raised to `power` iteratively; return 0 for negative exponents and do not introduce an unsupported overflow requirement.
- **Validation and edge cases:** Check the provided example, exponent 0, exponent 1, negative exponents, zero base and negative bases.

## Learning Resources

- [Go by Example — For](https://gobyexample.com/for)
- [Go specification — Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
