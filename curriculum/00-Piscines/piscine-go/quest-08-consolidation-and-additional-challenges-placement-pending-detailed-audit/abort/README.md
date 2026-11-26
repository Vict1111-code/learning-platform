## abort

### Instructions

Write a function that returns the median of five `int` arguments.

### Expected function

```go
func Abort(a, b, c, d, e int) int {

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
	middle := piscine.Abort(2, 3, 8, 5, 7)
	fmt.Println(middle)
}
```

And its output :

```console
$ go run .
5
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification, not official).
- **Tech stack:** Go and the Go toolchain, terminal, and only original-source-permitted packages.
- **Skills and concepts:** Median of five integers, relative ordering, comparisons, duplicates and selection/sorting strategies.
- **Prerequisites:** `sortintegertable`, conditionals, integers and sorting fundamentals.
- **Expected learning outcomes:** Return the third element in the sorted order of five values (the median), not an average or a program-exit action.
- **Validation and edge cases:** Test ascending/descending permutations, all-equal values, repeated values, mixed negative/positive integers and the supplied example.

## Learning Resources

- [Go specification — Comparison operators](https://go.dev/ref/spec#Comparison_operators)
- [Go Tour — Slices](https://go.dev/tour/moretypes/7)

---

**Navigation:** [↑ Quest 8](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
