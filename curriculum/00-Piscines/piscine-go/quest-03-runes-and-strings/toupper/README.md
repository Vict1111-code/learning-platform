## toupper

### Instructions

Write a function that capitalizes each letter in a `string`.

### Expected function

```go
func ToUpper(s string) string {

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
	fmt.Println(piscine.ToUpper("Hello! How are you?"))
}
```

And its output :

```console
$ go run .
HELLO! HOW ARE YOU?
$
```

### Notions

- [strings/ToUpper](https://golang.org/pkg/strings/#ToUpper)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, Go toolchain; only source-permitted packages.
- **Skills and concepts:** Uppercase conversion, preserving punctuation, character iteration and producing a new string.
- **Prerequisites:** `isupper`, rune iteration and string construction.
- **Expected learning outcomes:** Return a transformed string whose letters are uppercased while retaining the other characters shown in the example.
- **Validation and edge cases:** Test lowercase, already-uppercase, mixed text, digits, punctuation and Unicode separately; the source does not specify the Unicode mapping policy.

## Learning Resources

- [strings.ToUpper reference](https://pkg.go.dev/strings#ToUpper)
- [Go strings and runes](https://go.dev/blog/strings)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
