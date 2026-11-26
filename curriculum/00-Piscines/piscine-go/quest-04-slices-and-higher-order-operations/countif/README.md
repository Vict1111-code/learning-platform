## countif

### Instructions

Write a function `CountIf` that returns, the number of elements of a `string` slice, for which the `f` function returns `true`.

### Expected function

```go
func CountIf(f func(string) bool, tab []string) int {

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
	tab1 := []string{"Hello", "how", "are", "you"}
	tab2 := []string{"This","1", "is", "4", "you"}
	answer1 := piscine.CountIf(piscine.IsNumeric, tab1)
	answer2 := piscine.CountIf(piscine.IsNumeric, tab2)
	fmt.Println(answer1)
	fmt.Println(answer2)
}
```

And its output :

```console
$ go run .
0
2
$
```

### Notions

- [Function literals](https://golang.org/ref/spec#Function_literals)
- [Function declaration](https://golang.org/ref/spec#Function_declarations)
- [Function types](https://golang.org/ref/spec#Function_types)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; respect original source constraints.
- **Skills and concepts:** Counting predicate matches, callback invocation, accumulators and linear traversal.
- **Prerequisites:** `any`, `foreach`, `[]string` and boolean predicates.
- **Expected learning outcomes:** Return the number of slice elements for which the callback returns true.
- **Validation and edge cases:** Test zero, one and multiple matches, repeated entries and empty slices.

## Learning Resources

- [Primary concept documentation](https://go.dev/ref/spec#Function_types)
- [Related documentation](https://gobyexample.com/for)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
