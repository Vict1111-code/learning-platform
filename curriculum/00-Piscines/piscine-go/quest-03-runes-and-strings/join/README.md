## join

### Instructions

Write a function that returns the concatenation of all the `string`s of a slice of `string`s **separated** by the separator passed as the argument `sep`.

### Expected function

```go
func Join(strs []string, sep string) string {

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
	toConcat := []string{"Hello!", " How", " are", " you?"}
	fmt.Println(piscine.Join(toConcat, ":"))
}
```

And its output :

```console
$ go run .
Hello!: How: are: you?
$
```

### Notions

- [strings/Join](https://golang.org/pkg/strings/#Join)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; honor the original import constraints.
- **Skills and concepts:** Delimiters inserted between elements, slice traversal, boundaries, and building a result without unwanted leading or trailing separators.
- **Prerequisites:** `basicjoin`, `concat`, iteration, string slices and conditional logic.
- **Expected learning outcomes:** Concatenate all strings with the supplied separator *between* adjacent elements, matching the stated contract.
- **Validation and edge cases:** Test empty/singleton slices, empty separator, empty elements and multiple elements. Preserve original spaces inside the elements.

## Learning Resources

- [strings.Join reference](https://pkg.go.dev/strings#Join)
- [Go slices](https://go.dev/tour/moretypes/7)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
