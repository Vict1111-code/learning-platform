## listmerge

### Instructions

Write a function `ListMerge` that places elements of a list `l2` at the end of another list `l1`.

- New elements should not be created!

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

func ListMerge(l1 *List, l2 *List) {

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

func PrintList(l *piscine.List) {
	it := l.Head
	for it != nil {
		fmt.Print(it.Data, " -> ")
		it = it.Next
	}
	fmt.Print(nil, "\n")
}

func main() {
	link := &piscine.List{}
	link2 := &piscine.List{}

	piscine.ListPushBack(link, "a")
	piscine.ListPushBack(link, "b")
	piscine.ListPushBack(link, "c")
	piscine.ListPushBack(link, "d")
	fmt.Println("-----first List------")
	PrintList(link)

	piscine.ListPushBack(link2, "e")
	piscine.ListPushBack(link2, "f")
	piscine.ListPushBack(link2, "g")
	piscine.ListPushBack(link2, "h")
	fmt.Println("-----second List------")
	PrintList(link2)

	fmt.Println("-----Merged List-----")
	piscine.ListMerge(link, link2)
	PrintList(link)
}
```

And its output :

```console
$ go run .
-----first List------
a -> b -> c -> d -> <nil>
-----second List------
e -> f -> g -> h -> <nil>
-----Merged List-----
a -> b -> c -> d -> e -> f -> g -> h -> <nil>
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; respect source constraints.
- **Skills and concepts:** Concatenating two `List` chains by relinking existing nodes, maintaining head/tail invariants, avoiding allocation.
- **Prerequisites:** `listpushback`, `listlast`, `nil` lists and pointer fields.
- **Expected learning outcomes:** Append nodes from `l2` to `l1` without creating new nodes.
- **Validation and edge cases:** Test empty first/second list and both nonempty; source does not define `l2` state after merge.

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [Go specification — Pointer types](https://go.dev/ref/spec#Pointer_types)
- [Tree traversal — reference](https://en.wikipedia.org/wiki/Tree_traversal)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
