## listpushfront

### Instructions

Write a function `ListPushFront` that inserts a new element `NodeL` at the beginning of the list `l` while using the structure `List`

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

func ListPushFront(l *List, data interface{}) {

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
	piscine.ListPushFront(link, "man")
	piscine.ListPushFront(link, "how are you")

	it := link.Head
	for it != nil {
		fmt.Print(it.Data, " ")
		it = it.Next
	}
	fmt.Println()
}
```

And its output :

```console
$ go run .
how are you man Hello
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go, Go compiler and terminal; use only source-permitted packages.
- **Skills and concepts:** Singly linked list nodes, head insertion, head/tail invariants, pointer fields.
- **Prerequisites:** Structs, pointers, heap-allocated nodes and `nil` checks.
- **Expected learning outcomes:** Insert a new node before the current head, updating tail when the list was empty.
- **Validation and edge cases:** Test empty and nonempty lists; head order and tail invariants.

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
