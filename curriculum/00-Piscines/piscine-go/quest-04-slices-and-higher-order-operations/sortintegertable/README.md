## sortintegertable

### Instructions

- Write a function that reorders a slice of `int` in ascending order.

### Expected function

```go
func SortIntegerTable(table []int) {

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
	s := []int{5,4,3,2,1,0}
	piscine.SortIntegerTable(s)
	fmt.Println(s)
}
```

And its output :

```console
$ go run .
[0 1 2 3 4 5]
$
```

---

## Skills, Tech Stack & Concepts

- **Task requirements in focus:** - Write a function that reorders a slice of int in ascending order.
- **Core concepts:** searching, sorting, structure design and complexity.
- **Tech stack:** Go, structs, pointers and functions, terminal.
- **Prerequisites:** Struct types, pointers, recursion, loops, data structure invariants.
- **Expected learning:** Preserve valid links and ordering in a structure, implement the requested traversal or mutation, test empty and one-node cases and explain time/space complexity.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go methods and interfaces](https://go.dev/tour/methods/1)
- [Effective Go](https://go.dev/doc/effective_go)
