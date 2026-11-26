## splitwhitespaces

### Instructions

Write a function that separates the words of a `string` and puts them in a `string slice`.

The separators are spaces, tabs and newlines.

### Expected function

```go
func SplitWhiteSpaces(s string) []string {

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
	fmt.Printf("%#v\n", piscine.SplitWhiteSpaces("Hello how are you?"))
}
```

And its output :

```console
$ go run .
[]string{"Hello", "how", "are", "you?"}
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; honor the original import constraints.
- **Skills and concepts:** Token boundaries, spaces/tabs/newlines as delimiters, string slices, repeated separator handling.
- **Prerequisites:** Strings, runes, slices, loops and substring construction.
- **Expected learning outcomes:** Return the words of an input string as a `[]string`, splitting on the three separator types explicitly named in the statement.
- **Validation and edge cases:** Check adjacent separators, leading/trailing whitespace, tabs, newlines and an empty string. Other Unicode whitespace is outside the explicit separator list.

## Learning Resources

- [strings.Fields reference — comparison](https://pkg.go.dev/strings#Fields)
- [Go slices](https://go.dev/tour/moretypes/7)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
