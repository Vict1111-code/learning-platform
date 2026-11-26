## isupper

### Instructions

Write a function that returns `true` if the `string` passed as parameter contains only uppercase characters, otherwise, returns `false`.

### Expected function

```go
func IsUpper(s string) bool {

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
	fmt.Println(piscine.IsUpper("HELLO"))
	fmt.Println(piscine.IsUpper("HELLO!"))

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

- **Estimated difficulty:** Beginner (editorial, not official).
- **Tech stack:** Go, terminal, Go toolchain; only source-permitted packages.
- **Skills and concepts:** Uppercase-character classification, loop predicates and early termination.
- **Prerequisites:** `islower`, `isalpha`, string iteration and boolean expressions.
- **Expected learning outcomes:** Return true only when all characters are uppercase, rejecting punctuation as shown by the sample.
- **Validation and edge cases:** Check all-uppercase input, mixed case, digits, punctuation and empty strings; Unicode scope and empty-string behavior are not explicit in the statement.

## Learning Resources

- [Go unicode.IsUpper](https://pkg.go.dev/unicode#IsUpper)
- [Go rune literals](https://go.dev/ref/spec#Rune_literals)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
