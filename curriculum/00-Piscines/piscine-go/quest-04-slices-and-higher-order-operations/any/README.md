## any

### Instructions

Write a function `Any` that returns `true`, for a `string` slice :

- if, when that `string` slice is passed through an `f` function, at least one element returns `true`.

### Expected function

```go
func Any(f func(string) bool, a []string) bool {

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
	a1 := []string{"Hello", "how", "are", "you"}
	a2 := []string{"This", "is", "4", "you"}

	result1 := piscine.Any(piscine.IsNumeric, a1)
	result2 := piscine.Any(piscine.IsNumeric, a2)

	fmt.Println(result1)
	fmt.Println(result2)
}
```

And its output :

```console
$ go run .
false
true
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
- **Skills and concepts:** Existential predicates, short-circuit reasoning and higher-order function calls.
- **Prerequisites:** `map`, `isnumeric`, boolean logic and `[]string`.
- **Expected learning outcomes:** Return true when at least one string satisfies the supplied predicate and false otherwise.
- **Validation and edge cases:** Test no matches, an early match, a late match and empty slices.

## Learning Resources

- [Primary concept documentation](https://go.dev/ref/spec#Function_types)
- [Related documentation](https://go.dev/tour/flowcontrol/5)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
