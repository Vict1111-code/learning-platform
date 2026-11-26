## recursivepower

### Instructions

Write a **recursive** function that returns the value of `nb` to the power of `power`.

Negative powers will return `0`. Overflows do **not** have to be dealt with.

`for` is **forbidden** for this exercise.

### Expected function

```go
func RecursivePower(nb int, power int) int {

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
	fmt.Println(piscine.RecursivePower(4, 3))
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

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; only source-permitted imports.
- **Skills and concepts:** Recursive exponentiation, base case for exponent zero, termination and negative-exponent handling.
- **Prerequisites:** `iterativepower`, `recursivefactorial`, conditional branches and function calls.
- **Expected learning outcomes:** Compute integer powers recursively without using `for`, returning 0 for negative exponents. Overflow handling is not required.
- **Validation and edge cases:** Check zero and positive exponents, negative exponents, zero base and negative base; follow the no-`for` constraint.

## Learning Resources

- [Go by Example — Recursion](https://gobyexample.com/recursion)
- [Go specification — Function declarations](https://go.dev/ref/spec#Function_declarations)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
