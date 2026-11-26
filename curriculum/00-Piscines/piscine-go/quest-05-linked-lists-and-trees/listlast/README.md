## listlast

### Instructions

Write a function `ListLast` that returns the `Data` interface of the last element of a linked list `l`.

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

func ListLast(l *List) interface{} {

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
	link2 := &piscine.List{}

	piscine.ListPushBack(link, "three")
	piscine.ListPushBack(link, 3)
	piscine.ListPushBack(link, "1")

	fmt.Println(piscine.ListLast(link))
	fmt.Println(piscine.ListLast(link2))
}
```

And its output :

```console
$ go run .
1
<nil>
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial classification).
- **Tech stack:** Go, Go compiler and terminal; use only source-permitted packages.
- **Skills and concepts:** Finding the final node's `Data`, empty-list handling and tail semantics.
- **Prerequisites:** `listsize`, node traversal and `interface{}`.
- **Expected learning outcomes:** Return the last node's data or nil for an empty list.
- **Validation and edge cases:** Test empty and populated lists; mixed data types.

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
