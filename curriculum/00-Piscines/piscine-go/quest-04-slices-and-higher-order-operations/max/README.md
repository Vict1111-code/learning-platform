## max

### Instructions

Write a function `Max` that will return the maximum value in a slice of integers. If the slice is empty it will return 0.

### Expected function

```go
func Max(a []int) int {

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
	a := []int{23, 123, 1, 11, 55, 93}
	max := piscine.Max(a)
	fmt.Println(max)
}
```

And its output :

```console
$ go run .
123
$
```

---

## Skills, Tech Stack & Concepts

- **Task requirements in focus:** Write a function Max that will return the maximum value in a slice of integers. If the slice is empty it will return 0.
- **Core concepts:** searching, sorting, structure design and complexity.
- **Tech stack:** Go, structs, pointers and functions, terminal.
- **Prerequisites:** Struct types, pointers, recursion, loops, data structure invariants.
- **Expected learning:** Preserve valid links and ordering in a structure, implement the requested traversal or mutation, test empty and one-node cases and explain time/space complexity.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go methods and interfaces](https://go.dev/tour/methods/1)
- [Effective Go](https://go.dev/doc/effective_go)
