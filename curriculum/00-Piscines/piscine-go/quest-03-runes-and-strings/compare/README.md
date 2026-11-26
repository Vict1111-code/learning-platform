## compare

### Instructions

Write a function that behaves like the `Compare` function.

### Expected function

```go
func Compare(a, b string) int {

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
	fmt.Println(piscine.Compare("Hello!", "Hello!"))
	fmt.Println(piscine.Compare("Salut!", "lut!"))
	fmt.Println(piscine.Compare("Ola!", "Ol"))
}
```

And its output :

```console
$ go run .
0
-1
1
$
```

### Notions

- [strings/Compare](https://golang.org/pkg/strings/#Compare)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only source-permitted packages.
- **Skills and concepts:** Lexicographical string comparison, ordered byte sequences, equality and the three-way negative/zero/positive contract.
- **Prerequisites:** String comparisons, iteration, ASCII/UTF-8 fundamentals and integer return values.
- **Expected learning outcomes:** Return zero for equal strings, a negative integer when the first sorts before the second, and a positive integer when it sorts after, matching `strings.Compare` behavior.
- **Validation and edge cases:** Test equal strings, proper prefixes, empty strings, different case and strings differing in the first or last position.

## Learning Resources

- [strings.Compare reference](https://pkg.go.dev/strings#Compare)
- [Go comparison operators](https://go.dev/ref/spec#Comparison_operators)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
