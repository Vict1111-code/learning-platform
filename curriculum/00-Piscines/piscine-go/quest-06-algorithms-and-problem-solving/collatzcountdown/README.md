## collatzcountdown

### Instructions

Write a function, `CollatzCountdown`, that returns the number of steps necessary to reach 1 using the [collatz countdown](https://en.wikipedia.org/wiki/Collatz_conjecture).

- It must return `-1` if `start` is equal to `0` or negative.

### Expected function

```go
func CollatzCountdown(start int) int {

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
	steps := piscine.CollatzCountdown(12)
	fmt.Println(steps)
}
```

And its output :

```console
$ go run .
9
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Go toolchain, terminal and the original exercise's permitted packages.
- **Skills and concepts:** Iterative sequences, odd/even branching, termination conditions, step counting and numeric growth.
- **Prerequisites:** `isnegative`, loops, remainder arithmetic and integer comparisons.
- **Expected learning outcomes:** Count the transitions needed to reach 1, and return -1 for a starting value less than or equal to zero.
- **Validation and edge cases:** Test 1 (zero transitions), supplied 12 (nine steps), zero and negative inputs; large values can overflow an `int` and that behavior is not specified.

## Learning Resources

- [Collatz conjecture](https://en.wikipedia.org/wiki/Collatz_conjecture)
- [Go by Example — For loops](https://gobyexample.com/for)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
