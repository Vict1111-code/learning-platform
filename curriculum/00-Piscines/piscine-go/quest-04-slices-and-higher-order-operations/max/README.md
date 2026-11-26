## max

### Instructions

Write a function `Max` that will return the maximum value in a slice of integers. If the slice is empty it will return 0.

### Expected function

```go
func Max(a []int) int {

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
	a := []int{23, 123, 1, 11, 55, 93}
	max := piscine.Max(a)
	fmt.Println(max)
}
```

And its output :

```console
$ go run .
123
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; respect source constraints.
- **Skills and concepts:** Maximum reduction, negative integers, first-element initialization and empty-input contract.
- **Prerequisites:** Slice traversal, comparison operators and variables.
- **Expected learning outcomes:** Return the largest integer in the slice, or 0 for an empty slice.
- **Validation and edge cases:** Test all-negative values, duplicates, single-element slices and empty input; avoid initializing the maximum to 0 for nonempty slices.

## Learning Resources

- [Primary documentation](https://gobyexample.com/for)
- [Related documentation](https://go.dev/tour/moretypes/7)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
