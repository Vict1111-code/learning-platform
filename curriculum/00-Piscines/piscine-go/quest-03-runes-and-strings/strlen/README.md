## strlen

### Instructions

- Write a function that counts the `runes` of a `string` and that returns that count.

### Expected function

```go
func StrLen(s string) int {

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
	l := piscine.StrLen("Hello World!")
	fmt.Println(l)
}
```

And its output :

```console
$ go run .
12
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only packages allowed by the original exercise.
- **Skills and concepts:** Counting Unicode code points (`rune` values) in a Go string rather than raw UTF-8 bytes.
- **Prerequisites:** Functions, `for ... range`, strings and the distinction between bytes and runes.
- **Expected learning outcomes:** Count the runes in a string, including strings containing multibyte UTF-8 characters.
- **Validation and edge cases:** Test empty input, ASCII strings and multibyte Unicode; distinguish the result from `len(s)`.

## Learning Resources

- [Go blog — Strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example — Strings and Runes](https://gobyexample.com/strings-and-runes)
- [Go specification — For statements](https://go.dev/ref/spec#For_statements)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
