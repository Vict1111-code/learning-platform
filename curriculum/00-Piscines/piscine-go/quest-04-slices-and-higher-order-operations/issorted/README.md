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

- **Exercise goal:** Write a function IsSorted() that returns true , if the slice of int is sorted, otherwise returns false . - The function passed as an argument func(a, b int) returns a positive int if the first argument is greater than the second argume
- **Skills and concepts:** typed slices, iteration, callbacks, sorting and complexity.
- **Tech stack:** Go, pointers and typed collections, terminal and source-allowed packages.
- **Prerequisites:** Control flow, slices, structs, pointers and function signatures, depending on the original task.
- **Expected learning:** Meet the original function contract, reason about mutability and invariants, test empty/singleton and boundary cases, and explain time/space costs.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go slices](https://go.dev/tour/moretypes/7)
- [Effective Go](https://go.dev/doc/effective_go)
