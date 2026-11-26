## listat

### Instructions

Write a function `ListAt` that takes a pointer to the head of the list `l` and an `int pos` as parameters. This function should return the pointer to the `NodeL` in the position `pos` of the linked list `l`.

- In case of error the function should return `nil`.

### Expected function and structure

```go
type NodeL struct {
	Data interface{}
	Next *NodeL
}


func ListAt(l *NodeL, pos int) *NodeL{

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

	piscine.ListPushBack(link, "hello")
	piscine.ListPushBack(link, "how are")
	piscine.ListPushBack(link, "you")
	piscine.ListPushBack(link, 1)

	fmt.Println(piscine.ListAt(link.Head, 3).Data)
	fmt.Println(piscine.ListAt(link.Head, 1).Data)
	fmt.Println(piscine.ListAt(link.Head, 7))
}
```

And its output :

```console
$ go run .
1
how are
<nil>
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go, Go compiler and terminal; use only source-permitted packages.
- **Skills and concepts:** Zero-based indexing, traversing from `*NodeL`, invalid-position behavior.
- **Prerequisites:** `listsize`, integer counters and node pointers.
- **Expected learning outcomes:** Return a pointer to the node at the requested zero-based position or nil when unavailable.
- **Validation and edge cases:** Test positions 0, 1, last, negative and out of bounds.

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
