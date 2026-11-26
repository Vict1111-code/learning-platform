## findnextprime

### Instructions

Write a function that returns the first prime number that is equal or superior to the `int` passed as parameter.

The function must be optimized in order to avoid time-outs with the tester.

(We consider that only positive numbers can be prime numbers)

### Expected function

```go
func FindNextPrime(nb int) int {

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
	fmt.Println(piscine.FindNextPrime(5))
	fmt.Println(piscine.FindNextPrime(4))
}
```

And its output :

```console
$ go run .
5
5
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate–Advanced (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; only source-permitted imports.
- **Skills and concepts:** Prime candidate search, efficient primality tests, loop termination, reuse of prior logic and algorithm complexity.
- **Prerequisites:** `isprime`, loops, integer comparisons and remainder arithmetic.
- **Expected learning outcomes:** Return the smallest prime number greater than or equal to the input, with enough efficiency to avoid tester timeouts.
- **Validation and edge cases:** Check inputs below 2, existing primes, composites and large candidate values.

## Learning Resources

- [Go by Example — For](https://gobyexample.com/for)
- [Go specification — Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [Trial division — background](https://en.wikipedia.org/wiki/Trial_division)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
