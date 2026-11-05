## unmatch

### Instructions

Write a function, `Unmatch`, that returns the element of the slice that does not have a correspondent pair.

- If all the number have a correspondent pair, it should return `-1`.

### Expected function

```go
func Unmatch(a []int) int {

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
	a := []int{1, 2, 3, 1, 2, 3, 4}
	unmatch := piscine.Unmatch(a)
	fmt.Println(unmatch)
}
```

And its output :

```console
$ go run .
4
$
```

---

## Skills, Tech Stack & Concepts

- **Task requirements in focus:** Write a function, Unmatch , that returns the element of the slice that does not have a correspondent pair. - If all the number have a correspondent pair, it should return -1 .
- **Core concepts:** searching, sorting, structure design and complexity.
- **Tech stack:** Go, structs, pointers and functions, terminal.
- **Prerequisites:** Struct types, pointers, recursion, loops, data structure invariants.
- **Expected learning:** Preserve valid links and ordering in a structure, implement the requested traversal or mutation, test empty and one-node cases and explain time/space complexity.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go methods and interfaces](https://go.dev/tour/methods/1)
- [Effective Go](https://go.dev/doc/effective_go)
