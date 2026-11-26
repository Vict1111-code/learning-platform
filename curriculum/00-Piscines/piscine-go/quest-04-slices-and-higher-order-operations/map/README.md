## map

### Instructions

Write a function `Map` that, for an `int` slice, applies a function of this type `func(int) bool` on each element of that slice and returns a slice of all the return values.

### Expected function

```go
func Map(f func(int) bool, a []int) []bool {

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
	a := []int{1, 2, 3, 4, 5, 6}
	result := piscine.Map(piscine.IsPrime, a)
	fmt.Println(result)
}
```

And its output :

```console
$ go run .
[false true true false true false]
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
- **Skills and concepts:** Callback transformations, output allocation, `func(int) bool` and position-preserving mapping.
- **Prerequisites:** `foreach`, `isprime`, function values and slices.
- **Expected learning outcomes:** Produce a `[]bool` of results corresponding in order to each input element.
- **Validation and edge cases:** Test empty input and mixtures of values whose predicate evaluates true and false; note this is not Go's `map` data type.

## Learning Resources

- [Primary concept documentation](https://go.dev/ref/spec#Function_types)
- [Related documentation](https://go.dev/tour/moretypes/13)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
