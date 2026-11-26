## isnumeric

### Instructions

Write a function that returns `true` if the `string` passed as a parameter contains only numerical characters, otherwise, returns `false`.

### Expected function

```go
func IsNumeric(s string) bool {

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
	fmt.Println(piscine.IsNumeric("010203"))
	fmt.Println(piscine.IsNumeric("01,02,03"))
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

- **Estimated difficulty:** Beginner (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only source-permitted packages.
- **Skills and concepts:** Digit-only validation, iteration, comparisons and early return on invalid input.
- **Prerequisites:** String iteration, numeric character ranges and boolean return values.
- **Expected learning outcomes:** Determine whether every character in the string meets the numeric-character requirement without parsing an integer.
- **Validation and edge cases:** Test digit strings, punctuation, signs and spaces. The statement does not explicitly settle the empty-string case or the treatment of non-ASCII numeric characters.

## Learning Resources

- [unicode.IsDigit reference](https://pkg.go.dev/unicode#IsDigit)
- [Go rune literals](https://go.dev/ref/spec#Rune_literals)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
