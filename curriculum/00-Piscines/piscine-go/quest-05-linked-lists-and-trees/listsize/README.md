## listsize

### Instructions

Write a function `ListSize` that returns the number of elements in a linked list `l`.

### Expected function and structure

```go
type NodeL struct {
	Data interface{}
	Next *NodeL
}

type List struct {
	Head *NodeL
	Tail *NodeL
}

func ListSize(l *List) int {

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
	link := &piscine.List{}

	piscine.ListPushFront(link, "Hello")
	piscine.ListPushFront(link, "2")
	piscine.ListPushFront(link, "you")
	piscine.ListPushFront(link, "man")

	fmt.Println(piscine.ListSize(link))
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

- **Estimated difficulty:** Beginner (editorial classification).
- **Tech stack:** Go, Go compiler and terminal; use only source-permitted packages.
- **Skills and concepts:** List traversal through `Next` and counting nodes.
- **Prerequisites:** `listpushback`, loops and `nil` termination.
- **Expected learning outcomes:** Return the number of reachable nodes without mutating links.
- **Validation and edge cases:** Test empty, singleton and multiple-node lists.

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
