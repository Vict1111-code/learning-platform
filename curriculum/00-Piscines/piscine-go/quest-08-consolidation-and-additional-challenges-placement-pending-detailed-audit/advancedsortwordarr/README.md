## advancedsortwordarr

### Instructions

Write a function `AdvancedSortWordArr` that sorts a slice of `string`, based on the function `f` passed in parameter.

### Expected function

```go
func AdvancedSortWordArr(a []string, f func(a, b string) int) {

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
	piscine.AdvancedSortWordArr(result, piscine.Compare)

	fmt.Println(result)
}
```

And its output :

```console
$ go run .
[1 2 3 A B C a b c]
$
```

### Notions

- [Function literals](https://golang.org/ref/spec#Function_literals)
- [Function declaration](https://golang.org/ref/spec#Function_declarations)
- [Function types](https://golang.org/ref/spec#Function_types)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate–Advanced (editorial classification, not official).
- **Tech stack:** Go and the Go toolchain, terminal, and only original-source-permitted packages.
- **Skills and concepts:** Comparator callbacks, higher-order sorting, in-place mutations, custom ordering and comparator consistency.
- **Prerequisites:** `sortwordarr`, `issorted`, `compare`, function types and slice traversal.
- **Expected learning outcomes:** Sort a slice according to the provided `func(a, b string) int` comparison function, preserving the result in the original slice.
- **Validation and edge cases:** Check the source's mixed-case example, an empty slice, duplicates and a second custom comparator; respect the supplied comparator instead of hardcoding ASCII order.

## Learning Resources

- [Go specification — Function types](https://go.dev/ref/spec#Function_types)
- [slices.SortFunc — reference behavior](https://pkg.go.dev/slices#SortFunc)

---

**Navigation:** [↑ Quest 8](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
