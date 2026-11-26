## concatparams

### Instructions

Write a function that takes the arguments received in parameters and returns them as a `string`.
The `string` is the result of all the arguments concatenated with a newline (`\n`) between.

### Expected function

```go
func ConcatParams(args []string) string {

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
	test := []string{"Hello", "how", "are", "you?"}
	fmt.Println(piscine.ConcatParams(test))
}
```

And its output :

```console
$ go run .
Hello
how
are
you?
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, standard libraries only where the original task allows.
- **Skills and concepts:** Joining an argument slice with newline delimiters, functions and string construction.
- **Prerequisites:** `basicjoin`, `join`, slices and string returns.
- **Expected learning outcomes:** Return one string containing the supplied elements separated by newline characters.
- **Validation and edge cases:** Test empty and singleton slices, multiple elements and embedded spaces; trailing newline policy is not explicitly specified.

## Learning Resources

- [strings.Join reference](https://pkg.go.dev/strings#Join)
- [Go slices](https://go.dev/tour/moretypes/7)

---

**Navigation:** [↑ Quest 7](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
