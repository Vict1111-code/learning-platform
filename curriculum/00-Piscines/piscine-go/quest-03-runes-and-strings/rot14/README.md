## rot14

### Instructions

Write a function `rot14` that returns the `string` within the parameter transformed into a `rot14 string`.
Each letter will be replaced by the letter 14 spots ahead in the alphabetical order.

- 'z' becomes 'n' and 'Z' becomes 'N'. The case of the letter stays the same.

### Expected function

```go
func Rot14(s string) string {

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
	result := piscine.Rot14("Hello! How are You?")

	for _, r := range result {
		z01.PrintRune(r)
	}
	z01.PrintRune('\n')
}
```

And its output :

```console
$ go run .
Vszzc! Vck ofs Mci?
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; honor the original import constraints.
- **Skills and concepts:** Alphabetical rotation by 14 positions, wraparound with modulo 26, case preservation and nonletter passthrough.
- **Prerequisites:** Loops, arithmetic, string iteration and character ranges.
- **Expected learning outcomes:** Transform each alphabetical character by ROT14 while keeping letter case and preserving spaces or punctuation.
- **Validation and edge cases:** Check a/z and A/Z boundaries, mixed-case text, punctuation, empty strings and rotation wraparound.

## Learning Resources

- [Go specification — Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [Go by Example — Strings and Runes](https://gobyexample.com/strings-and-runes)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
