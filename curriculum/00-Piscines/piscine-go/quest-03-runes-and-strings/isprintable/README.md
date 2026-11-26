## isprintable

### Instructions

Write a function that returns `true` if the `string` passed as a parameter contains only printable characters, otherwise, returns `false`.

### Expected function

```go
func IsPrintable(s string) bool {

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
	fmt.Println(piscine.IsPrintable("Hello"))
	fmt.Println(piscine.IsPrintable("Hello\n"))

}
```

And its output :

```console
$ go run .
true
false
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, Go toolchain; only source-permitted packages.
- **Skills and concepts:** Printable versus control characters, newline and tab detection, rune iteration.
- **Prerequisites:** String iteration, boolean predicates and character classification.
- **Expected learning outcomes:** Determine whether every character in the input is printable; distinguish visible characters from control characters.
- **Validation and edge cases:** Test ordinary letters and the shown newline case, as well as tabs and other controls; Unicode classification and empty-input behavior remain unspecified.

## Learning Resources

- [Go unicode.IsPrint](https://pkg.go.dev/unicode#IsPrint)
- [Go strings and runes](https://go.dev/blog/strings)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
