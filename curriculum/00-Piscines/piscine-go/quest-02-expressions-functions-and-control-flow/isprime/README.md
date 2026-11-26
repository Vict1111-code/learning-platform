## isprime

### Instructions

Write a function that returns `true` if the `int` passed as parameter is a prime number. Otherwise it returns `false`.

The function must be optimized in order to avoid time-outs with the tester.

(We consider that only positive numbers can be prime numbers)

(We also consider that 1 is **not** a prime number)

### Expected function

```go
func IsPrime(nb int) bool {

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
	fmt.Println(piscine.IsPrime(5))
	fmt.Println(piscine.IsPrime(4))
}
```

And its output :

```console
$ go run .
true
false
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** Primality, divisibility, trial division to the square-root bound, time complexity and avoiding unnecessary divisors.
- **Prerequisites:** Integer remainder, loops, comparisons and the perfect-square concept from `sqrt`.
- **Expected learning outcomes:** Return `true` precisely for prime positive integers, including efficient performance for larger inputs.
- **Validation and edge cases:** Check negative values, 0, 1, 2, small composites, perfect squares and larger primes; analyze the trial-division cost.

## Learning Resources

- [Go specification — Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [Go by Example — For](https://gobyexample.com/for)
- [Trial division — background](https://en.wikipedia.org/wiki/Trial_division)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
