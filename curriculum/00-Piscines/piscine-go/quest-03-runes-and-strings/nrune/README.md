## nrune

### Instructions

Write a function that returns the nth `rune` of a `string`. If not possible, it returns `0`.

### Expected function

```go
func NRune(s string, n int) rune {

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
	z01.PrintRune(piscine.NRune("Hello!", 3))
	z01.PrintRune(piscine.NRune("Salut!", 2))
	z01.PrintRune(piscine.NRune("Bye!", -1))
	z01.PrintRune(piscine.NRune("Bye!", 5))
	z01.PrintRune(piscine.NRune("Ola!", 4))
	z01.PrintRune('\n')
}
```

And its output :

```console
$ go run .
la!
$
```

### Notions

- [rune-literals](https://golang.org/ref/spec#Rune_literals)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only packages allowed by the original exercise.
- **Skills and concepts:** One-based rune indexing, bounds checks, nonpositive positions and returning the zero rune on failure.
- **Prerequisites:** `firstrune`, `lastrune`, integer counters and `range` over strings.
- **Expected learning outcomes:** Return the nth rune, or 0 when that position does not exist, as explicitly required.
- **Validation and edge cases:** Verify n=1, n=length, n=0, negative n, out-of-range n and strings with multibyte runes.

## Learning Resources

- [Go blog — Strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example — Strings and Runes](https://gobyexample.com/strings-and-runes)
- [Go specification — For statements](https://go.dev/ref/spec#For_statements)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
