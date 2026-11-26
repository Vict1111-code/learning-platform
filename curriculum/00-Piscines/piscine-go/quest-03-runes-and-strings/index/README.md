## index

### Instructions

Write a function that behaves like the `Index` function.

### Expected function

```go
func Index(s string, toFind string) int {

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
	fmt.Println(piscine.Index("Hello!", "l"))
	fmt.Println(piscine.Index("Salut!", "alu"))
	fmt.Println(piscine.Index("Ola!", "hOl"))
}
```

And its output :

```console
$ go run .
2
1
-1
$
```

### Notions

- [strings/Index](https://golang.org/pkg/strings/#Index)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, Go toolchain; only source-permitted packages.
- **Skills and concepts:** Substring searching, byte offsets, substring matching and not-found sentinel `-1`.
- **Prerequisites:** `compare`, string indexing, loops and equality tests.
- **Expected learning outcomes:** Match the behavior of `strings.Index`, returning the byte index of the first occurrence of the searched substring or -1.
- **Validation and edge cases:** Test first, middle and missing matches, empty needle and UTF-8 text; byte offsets, not rune positions, match the referenced API.

## Learning Resources

- [strings.Index reference](https://pkg.go.dev/strings#Index)
- [Go strings and runes](https://go.dev/blog/strings)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
