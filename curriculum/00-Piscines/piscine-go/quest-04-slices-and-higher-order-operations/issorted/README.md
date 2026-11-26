## issorted

### Instructions

Write a function `IsSorted()` that returns `true`, if the slice of `int` is sorted, otherwise returns `false`.

- The function passed as an argument `func(a, b int)` returns a positive `int` if the first argument is greater than the second argument, it returns `0` if they are equal and it returns a negative `int` otherwise.

- To do your testing you have to write your own `f` function.

### Expected function

```go
func IsSorted(f func(a, b int) int, a []int) bool {

}
```

### Usage

Here is a possible program to test your function (without `f`):

```go
package main

import (
	"fmt"
)

func main() {
	a1 := []int{0, 1, 2, 3, 4, 5}
	a2 := []int{0, 2, 1, 3}

	result1 := IsSorted(f, a1)
	result2 := IsSorted(f, a2)

	fmt.Println(result1)
	fmt.Println(result2)
}
```

And its output:

```console
$ go run .
true
false
$
```

### Notions

- [Function literals](https://golang.org/ref/spec#Function_literals)
- [Function declaration](https://golang.org/ref/spec#Function_declarations)
- [Function types](https://golang.org/ref/spec#Function_types)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate–Advanced (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; respect original source constraints.
- **Skills and concepts:** Comparator contracts, adjacent-order invariants, ordering direction and input validation.
- **Prerequisites:** `sortintegertable`, `compare`, function values and loops.
- **Expected learning outcomes:** Determine whether input is sorted according to the supplied three-way comparator and construct a test comparator as instructed.
- **Validation and edge cases:** Test sorted, unsorted, duplicate, empty and singleton slices; do not assume a fixed ascending-only comparator.

## Learning Resources

- [Primary concept documentation](https://go.dev/ref/spec#Function_types)
- [Related documentation](https://pkg.go.dev/slices#IsSortedFunc)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
