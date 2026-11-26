## lastrune

### Instructions

Write a function that returns the last `rune` of a `string`.

### Expected function

```go
func LastRune(s string) rune {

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
	z01.PrintRune(piscine.LastRune("Hello!"))
	z01.PrintRune(piscine.LastRune("Salut!"))
	z01.PrintRune(piscine.LastRune("Ola!"))
	z01.PrintRune('\n')
}
```

And its output :

```console
$ go run .
!!!
$
```

### Notions

- [rune-literals](https://golang.org/ref/spec#Rune_literals)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only packages allowed by the original exercise.
- **Skills and concepts:** Tracking the final decoded rune, rune iteration and byte-versus-rune indexing.
- **Prerequisites:** `firstrune`, `strlen`, `for ... range` and UTF-8 basics.
- **Expected learning outcomes:** Return the last rune even when its UTF-8 representation spans multiple bytes.
- **Validation and edge cases:** Test ASCII and Unicode endings; empty-string behavior is not specified in the source.

## Learning Resources

- [Go blog — Strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example — Strings and Runes](https://gobyexample.com/strings-and-runes)
- [Go specification — For statements](https://go.dev/ref/spec#For_statements)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
