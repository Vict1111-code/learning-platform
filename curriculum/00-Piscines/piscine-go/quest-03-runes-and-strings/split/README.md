## split

### Instructions

Write a function that receives a string and a separator and returns a `slice of strings` that results of splitting the string `s` by the separator `sep`.

### Expected function

```go
func Split(s, sep string) []string {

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
	s := "HelloHAhowHAareHAyou?"
	fmt.Printf("%#v\n", piscine.Split(s, "HA"))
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
- **Skills and concepts:** Splitting by a string delimiter, substring search, repeated delimiter scanning and slice accumulation.
- **Prerequisites:** `index`, `splitwhitespaces`, slices and substring operations.
- **Expected learning outcomes:** Return the ordered segments produced by splitting the input on a potentially multicharacter separator.
- **Validation and edge cases:** Test the supplied multicharacter delimiter, repeated/leading/trailing delimiters and no-match input; the source does not clarify an empty separator.

## Learning Resources

- [strings.Split reference](https://pkg.go.dev/strings#Split)
- [strings.Index reference](https://pkg.go.dev/strings#Index)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
