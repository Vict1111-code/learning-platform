## isalpha

### Instructions

Write a function that returns `true` if the `string` passed as the parameter only contains alphanumerical characters or is empty, otherwise, and returns `false`.

### Expected function

```go
func IsAlpha(s string) bool {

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
	fmt.Println(piscine.IsAlpha("Hello! How are you?"))
	fmt.Println(piscine.IsAlpha("HelloHowareyou"))
	fmt.Println(piscine.IsAlpha("What's this 4?"))
	fmt.Println(piscine.IsAlpha("Whatsthis4"))

}
```

And its output :

```console
$ go run .
false
true
false
true
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only source-permitted packages.
- **Skills and concepts:** Alphanumeric character classification, inclusive character ranges, universal-quantification predicates and the explicit empty-string case.
- **Prerequisites:** Iteration, boolean conditions, rune or byte comparisons and early returns.
- **Expected learning outcomes:** Return true only for strings consisting entirely of alphanumeric characters, including the empty string as the instruction explicitly permits.
- **Validation and edge cases:** Check letters, digits, mixed alphanumeric characters, punctuation, spaces and empty input; the source does not define whether non-ASCII Unicode letters qualify.

## Learning Resources

- [unicode.IsLetter reference](https://pkg.go.dev/unicode#IsLetter)
- [Go rune literals](https://go.dev/ref/spec#Rune_literals)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
