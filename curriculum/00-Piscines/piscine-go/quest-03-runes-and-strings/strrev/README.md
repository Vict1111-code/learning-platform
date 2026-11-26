## strrev

### Instructions

- Write a function that reverses a `string`.

- This function will **return** the reversed `string`.

### Expected function

```go
func StrRev(s string) string {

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
	s := "Hello World!"
	s = piscine.StrRev(s)
	fmt.Println(s)
}
```

And its output :

```console
$ go run .
!dlroW olleH
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only packages allowed by the original exercise.
- **Skills and concepts:** Unicode-aware reversal, rune slices, string construction and the distinction between bytes and code points.
- **Prerequisites:** `nrune`, iteration, strings and rune slices.
- **Expected learning outcomes:** Reverse the order of runes and return the resulting string without reversing the bytes inside each UTF-8 encoded rune.
- **Validation and edge cases:** Test empty, single-rune, ASCII and multibyte Unicode strings; reversing grapheme clusters is beyond the source's explicit scope.

## Learning Resources

- [Go blog — Strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example — Strings and Runes](https://gobyexample.com/strings-and-runes)
- [Go specification — For statements](https://go.dev/ref/spec#For_statements)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
