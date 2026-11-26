## digitlen

### Instructions

Write a function `DigitLen()` that takes two integers as arguments and returns the times the first `int` can be divided by the second until it reaches zero.

- The second `int` must be between **_2_** and **_36_**. If not, the function returns `-1`.
- If the first `int` is negative, reverse the sign and count the digits.

### Expected function

```go
func DigitLen(n, base int) int {

}
```

### Usage

Here is a possible program to test your function:

```go
package main

import (
	"fmt"
)

func main() {
	fmt.Println(DigitLen(100, 10))
	fmt.Println(DigitLen(100, 2))
	fmt.Println(DigitLen(-100, 16))
	fmt.Println(DigitLen(100, -1))
}
```

And its output:

```console
$ go run . | cat -e
3$
7$
2$
-1$
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete the introductory Go exercises on variables, functions, control flow and the relevant strings, runes or slices topic. Read the original function signature before choosing an approach.

## Skills, Tech Stack & Concepts

Go, function contracts, iteration, boundary conditions, algorithmic reasoning and testing. **Subject focus:** Count digits in base 2–36; account for negative inputs and invalid base.

### Implementation checkpoints

1. Read and preserve the exact original API and any unusual input/output rules.
2. Identify the valid and invalid input classes and construct a small edge-case table.
3. Implement independently without modifying the original source contract.
4. Test against original examples and additional edge cases; describe time and space complexity.

### Assessment and edge-case notes

No claim is made here about private graders or hidden test cases. The source statement is authoritative. Compare any example inconsistencies carefully without editing the original.

## Learning Resources

- [Go language specification](https://go.dev/ref/spec)
- [A Tour of Go — basics and methods](https://go.dev/tour/list)
- [Go testing package](https://pkg.go.dev/testing)

### Provenance

[Original official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/digitlen/README.md); source Git blob SHA-1 `f8d3acaa1dfdef8ff2901838645f58ccd43149c9`. This independent editorial guide is not an official audit.

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
