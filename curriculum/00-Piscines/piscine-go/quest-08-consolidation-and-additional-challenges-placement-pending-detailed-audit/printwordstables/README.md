## printwordstables

### Instructions

Write a function that receives a `string slice` and prints each element of the slice in a seperate line.

### Expected function

```go
func PrintWordsTables(a []string) {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import "piscine"

func main() {
	a := piscine.SplitWhiteSpaces("Hello how are you?")
	piscine.PrintWordsTables(a)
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

- **Estimated difficulty:** Beginner (editorial classification, not official).
- **Tech stack:** Go and the Go toolchain, terminal, and only original-source-permitted packages.
- **Skills and concepts:** Iterating over a `[]string`, printing text, preserving element order and emitting exactly one newline per element.
- **Prerequisites:** `printstr`, `splitwhitespaces`, slice iteration and `for ... range`.
- **Expected learning outcomes:** Print each string slice element on a separate line in its original order.
- **Validation and edge cases:** Test empty, singleton and multi-element slices; preserve blank elements rather than treating them as an instruction to skip entries.

## Learning Resources

- [Go Tour — Range](https://go.dev/tour/moretypes/16)
- [Go specification — For statements](https://go.dev/ref/spec#For_statements)

---

**Navigation:** [↑ Quest 8](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
