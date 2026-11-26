## listsort

### Instructions

Write a function `ListSort` that sorts the nodes of a linked list by ascending order.

### Expected function and structure

```go
type NodeI struct {
	Data int
	Next *NodeI
}

func ListSort(l *NodeI) *NodeI {

}
```

> You will use **this** `NodeI` structure in subsequent exercises.

### Usage

Here is a possible program to test your function :

```go
package main

import (
	"fmt"

	"piscine"
)

func PrintList(l *piscine.NodeI) {
	it := l
	for it != nil {
		fmt.Print(it.Data, " -> ")
		it = it.Next
	}
	fmt.Print(nil, "\n")
}

func listPushBack(l *piscine.NodeI, data int) *piscine.NodeI {
	n := &piscine.NodeI{Data: data}

	if l == nil {
		return n
	}
	iterator := l
	for iterator.Next != nil {
		iterator = iterator.Next
	}
	iterator.Next = n
	return l
}

func main() {
	var link *piscine.NodeI

	link = listPushBack(link, 5)
	link = listPushBack(link, 4)
	link = listPushBack(link, 3)
	link = listPushBack(link, 2)
	link = listPushBack(link, 1)

	PrintList(piscine.ListSort(link))
}
```

And its output :

```console
$ go run .
1 -> 2 -> 3 -> 4 -> 5 -> <nil>
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Advanced (editorial classification).
- **Tech stack:** Go, Go compiler and terminal; follow the original exercise restrictions.
- **Skills and concepts:** Sorting singly linked nodes by `Data int`, changing head pointers and preserving links.
- **Prerequisites:** `sortintegertable`, linked-list traversal and pointer manipulation.
- **Expected learning outcomes:** Return a head for the integer-node list arranged in ascending order; note that this task introduces `NodeI` instead of `NodeL`.
- **Validation and edge cases:** Test nil, singleton, duplicates, negatives and reverse-sorted input.

## Learning Resources

- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go specification — Struct types](https://go.dev/ref/spec#Struct_types)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
