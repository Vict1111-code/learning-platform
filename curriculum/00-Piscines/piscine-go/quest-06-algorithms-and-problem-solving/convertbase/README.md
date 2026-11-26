## convertbase

### Instructions

Write a function that receives three arguments:

- `nbr`: A string representing a numberic value in a [base](https://simple.wikipedia.org/wiki/Base_(mathematics)).

- `baseFrom`: A string representing the base `nbr` it's using.

- `baseTo`: A string representing the base `nbr` should be represented in the returned value.

Only valid bases will be tested.

Negative numbers will not be tested.

### Expected function

```go
func ConvertBase(nbr, baseFrom, baseTo string) string {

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
	result := piscine.ConvertBase("101011", "01", "0123456789")
	fmt.Println(result)
}
```

And its output :

```console
$ go run .
43
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate–Advanced (editorial classification).
- **Tech stack:** Go toolchain, terminal and the original exercise's permitted packages.
- **Skills and concepts:** Two-stage radix conversion, composition of base parsing and digit formatting, repeated division.
- **Prerequisites:** `atoibase`, `printnbrbase`, string construction and integer arithmetic.
- **Expected learning outcomes:** Convert an unsigned numeric string from one valid base alphabet to another and return its representation.
- **Validation and edge cases:** Test the provided binary-to-decimal example, zero, single-digit values and different input/output bases. Both bases and inputs are guaranteed valid under the original statement.

## Learning Resources

- [Go arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [Go strings and runes](https://go.dev/blog/strings)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
