## iterativefactorial

### Instructions

Write an **iterative** function that returns the factorial of the `int` passed as parameter.

Errors (non possible values or overflows) will return `0`.

### Expected function

```go
func IterativeFactorial(nb int) int {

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
	arg := 4
	fmt.Println(piscine.IterativeFactorial(arg))
}
```

And its output :

```console
$ go run .
24
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** Factorial definition, iterative accumulation, loop bounds, zero factorial, negative-input rejection and integer-overflow detection.
- **Prerequisites:** `for` loops, integer multiplication, comparisons and function returns.
- **Expected learning outcomes:** Compute factorial iteratively, returning 0 for impossible inputs or overflow as required by the statement.
- **Validation and edge cases:** Check 0!, 1!, a small positive input, negative inputs and overflow boundaries for the runtime's `int` size.

## Learning Resources

- [Go by Example — For](https://gobyexample.com/for)
- [Go specification — Integer types](https://go.dev/ref/spec#Integer_types)
- [Go specification — Integer overflow](https://go.dev/ref/spec#Integer_overflow)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
