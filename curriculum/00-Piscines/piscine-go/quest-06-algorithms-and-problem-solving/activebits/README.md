## activebits

### Instructions

Write a function, `ActiveBits`, that returns the number of active `bits` (bits with the value 1) in the binary representation of an integer number.

### Expected function

```go
func ActiveBits(n int) int {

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
	fmt.Println(piscine.ActiveBits(7))
}
```

And its output :

```console
$ go run .
3
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Go toolchain, terminal and the original exercise's permitted packages.
- **Skills and concepts:** Binary representations, bitwise AND, right shifts and population count.
- **Prerequisites:** `printnbrbase`, nonnegative integer representations, loops and bitwise operators.
- **Expected learning outcomes:** Count bits set to 1 in an integer's binary representation.
- **Validation and edge cases:** Test zero, powers of two and all-ones patterns; the original statement does not define how to interpret negative integers.

## Learning Resources

- [Go bitwise operators](https://go.dev/ref/spec#Arithmetic_operators)
- [math/bits.OnesCount reference](https://pkg.go.dev/math/bits#OnesCount)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
