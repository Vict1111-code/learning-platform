## recursivefactorial

### Instructions

Write a **recursive** function that returns the factorial of the `int` passed as parameter.

Errors (non possible values or overflows) will return `0`.

`for` is **forbidden** for this exercise.

### Expected function

```go
func RecursiveFactorial(nb int) int {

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
	fmt.Println(piscine.RecursiveFactorial(arg))
}
```

```console
$ go run .
24
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** Recursive calls, base cases, termination, call stack, negative inputs and multiplication-overflow checks.
- **Prerequisites:** `iterativefactorial`, functions, conditional statements and the notion of a recursive call.
- **Expected learning outcomes:** Compute factorial recursively without using a `for` loop and return 0 on impossible values or overflow.
- **Validation and edge cases:** Check 0!, 1!, small factorials, negative inputs and overflow boundaries; respect the explicit prohibition on `for`.

## Learning Resources

- [Go by Example — Recursion](https://gobyexample.com/recursion)
- [Go specification — Integer overflow](https://go.dev/ref/spec#Integer_overflow)
- [Go specification — Function declarations](https://go.dev/ref/spec#Function_declarations)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
