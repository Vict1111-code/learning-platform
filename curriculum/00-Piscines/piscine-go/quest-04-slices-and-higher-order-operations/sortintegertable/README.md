## sortintegertable

### Instructions

- Write a function that reorders a slice of `int` in ascending order.

### Expected function

```go
func SortIntegerTable(table []int) {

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
	s := []int{5,4,3,2,1,0}
	piscine.SortIntegerTable(s)
	fmt.Println(s)
}
```

And its output :

```console
$ go run .
[0 1 2 3 4 5]
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; respect original source constraints.
- **Skills and concepts:** In-place ascending sort, comparisons, element swaps and nested iteration.
- **Prerequisites:** Slice indexing, loops, `swap` and integer comparisons.
- **Expected learning outcomes:** Reorder the caller's existing slice in ascending order without returning a replacement slice.
- **Validation and edge cases:** Test empty/singleton slices, duplicates, negatives, ascending and descending inputs.

## Learning Resources

- [Primary concept documentation](https://go.dev/tour/moretypes/7)
- [Related documentation](https://pkg.go.dev/slices#Sort)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
