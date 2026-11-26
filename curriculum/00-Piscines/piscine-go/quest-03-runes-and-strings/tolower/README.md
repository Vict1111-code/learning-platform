## tolower

### Instructions

Write a function that lower cases for each letter in a `string`.

### Expected function

```go
func ToLower(s string) string {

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
	fmt.Println(piscine.ToLower("Hello! How are you?"))
}
```

And its output :

```console
$ go run .
hello! how are you?
$
```

### Notions

- [strings/ToLower](https://golang.org/pkg/strings/#ToLower)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, Go toolchain; only source-permitted packages.
- **Skills and concepts:** Lowercase conversion, preserving nonletters, character iteration and string construction.
- **Prerequisites:** `toupper`, `islower`, string traversal and conditional transformations.
- **Expected learning outcomes:** Convert uppercase letters to lowercase without changing punctuation or spacing in the example.
- **Validation and edge cases:** Test uppercase, lowercase, mixed input, punctuation and Unicode separately; do not assume an unstated Unicode mapping policy.

## Learning Resources

- [strings.ToLower reference](https://pkg.go.dev/strings#ToLower)
- [Go strings and runes](https://go.dev/blog/strings)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
