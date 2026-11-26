## sortwordarr

### Instructions

Write a function `SortWordArr` that sorts by `ascii` (in ascending order) a `string` slice.

### Expected function

```go
func SortWordArr(a []string) {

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
	result := []string{"a", "A", "1", "b", "B", "2", "c", "C", "3"}
	piscine.SortWordArr(result)

	fmt.Println(result)
}
```

And its output :

```console
$ go run .
[1 2 3 A B C a b c]
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification, not official).
- **Tech stack:** Go and the Go toolchain, terminal, and only original-source-permitted packages.
- **Skills and concepts:** In-place sorting of strings, ASCII ordering, lexicographic comparisons, nested loops and swaps.
- **Prerequisites:** `compare`, `sortintegertable`, string comparisons and slice indexing.
- **Expected learning outcomes:** Sort the supplied string slice into ascending ASCII order, mutating the caller-visible slice.
- **Validation and edge cases:** Test uppercase/lowercase letters, digits, duplicate strings, already sorted arrays, empty and singleton slices.

## Learning Resources

- [Go specification — Comparison operators](https://go.dev/ref/spec#Comparison_operators)
- [Go slices.Sort — reference behavior](https://pkg.go.dev/slices#Sort)

---

**Navigation:** [↑ Quest 8](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
