## basicjoin

### Instructions

Write a function that returns a concatenated `string` from the 'strings' passed as arguments.

### Expected function

```go
func BasicJoin(elems []string) string {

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
	elems := []string{"Hello!", " How", " are", " you?"}
	fmt.Println(piscine.BasicJoin(elems))
}
```

And its output :

```console
$ go run .
Hello! How are you?
$
```

### Notions

- [string concatenation](https://golang.org/ref/spec#Arithmetic_operators)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; honor the original import constraints.
- **Skills and concepts:** Concatenating slice elements, iteration, string accumulation and ordered assembly.
- **Prerequisites:** `concat`, slice iteration, `[]string` and function return values.
- **Expected learning outcomes:** Join all input elements in order with no added separator.
- **Validation and edge cases:** Test an empty slice, singleton slice, empty elements and the supplied four-part example.

## Learning Resources

- [Go spec — Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [Go slices](https://go.dev/tour/moretypes/7)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
