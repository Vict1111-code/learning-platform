## appendrange

### Instructions

Write a function that takes an `int` min and an `int` max as parameters. The function should return a slice of `int`s with all the values between the min and max.

Min is included, and max is excluded.

If min is greater than or equal to max, a `nil` slice is returned.

`make` is not allowed for this exercise.

### Expected function

```go
func AppendRange(min, max int) []int {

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
	fmt.Println(piscine.AppendRange(5, 10))
	fmt.Println(piscine.AppendRange(10, 5))
}
```

And its output :

```console
$ go run .
[5 6 7 8 9]
[]
$
```

---

## Skills, Tech Stack & Concepts

- **Exercise goal:** Write a function that takes an int min and an int max as parameters. The function should return a slice of int s with all the values between the min and max. Min is included, and max is excluded. If min is greater than or equal to max,
- **Skills and concepts:** typed slices, iteration, callbacks, sorting and complexity.
- **Tech stack:** Go, pointers and typed collections, terminal and source-allowed packages.
- **Prerequisites:** Control flow, slices, structs, pointers and function signatures, depending on the original task.
- **Expected learning:** Meet the original function contract, reason about mutability and invariants, test empty/singleton and boundary cases, and explain time/space costs.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go slices](https://go.dev/tour/moretypes/7)
- [Effective Go](https://go.dev/doc/effective_go)
