## firstrune

### Instructions

Write a function that returns the first `rune` of a `string`.

### Expected function

```go
func FirstRune(s string) rune {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import (
	"piscine"

	"github.com/01-edu/z01"
)

func main() {
	z01.PrintRune(piscine.FirstRune("Hello!"))
	z01.PrintRune(piscine.FirstRune("Salut!"))
	z01.PrintRune(piscine.FirstRune("Ola!"))
	z01.PrintRune('\n')
}
```

And its output :

```console
$ go run .
HSO
$
```

### Notions

- [rune-literals](https://golang.org/ref/spec#Rune_literals)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only packages allowed by the original exercise.
- **Skills and concepts:** Obtaining the first Unicode code point from UTF-8 text; rune iteration and safe access.
- **Prerequisites:** `strlen`, strings, rune literals and `range` over strings.
- **Expected learning outcomes:** Return the first rune of the supplied string as a `rune`, rather than its first byte.
- **Validation and edge cases:** Test ASCII and multibyte leading runes. The original statement does not specify an empty-string result; document this ambiguity instead of inventing an official requirement.

## Learning Resources

- [Go blog — Strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example — Strings and Runes](https://gobyexample.com/strings-and-runes)
- [Go specification — For statements](https://go.dev/ref/spec#For_statements)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
