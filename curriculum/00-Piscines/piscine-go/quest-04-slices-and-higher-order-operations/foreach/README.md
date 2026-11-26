## foreach

### Instructions

Write a function `ForEach` that, for an `int` slice, applies a function on each element of that slice.

### Expected function

```go
func ForEach(f func(int), a []int) {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import "piscine"

func main() {
	a := []int{1, 2, 3, 4, 5, 6}
	piscine.ForEach(piscine.PrintNbr, a)
}
```

And its output :

```console
$ go run .
123456
$
```

### Notions

- [Function literals](https://golang.org/ref/spec#Function_literals)
- [Function declaration](https://golang.org/ref/spec#Function_declarations)
- [Function types](https://golang.org/ref/spec#Function_types)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; respect original source constraints.
- **Skills and concepts:** First-class functions, callbacks, parameterized behavior, traversal and side effects.
- **Prerequisites:** `printnbr`, function signatures, slices and loops.
- **Expected learning outcomes:** Apply a `func(int)` callback exactly once per slice element, in input order.
- **Validation and edge cases:** Test empty, singleton and multiple-element slices, including a callback with visible effects.

## Learning Resources

- [Primary concept documentation](https://go.dev/ref/spec#Function_types)
- [Related documentation](https://gobyexample.com/functions)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
