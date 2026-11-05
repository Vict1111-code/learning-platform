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

- **Task focus:** Write a function ListSort that sorts the nodes of a linked list by ascending order.
- **Concepts:** tree and list algorithms, recursion, structural invariants, pointer updates.
- **Tech stack:** Go compiler, terminal, standard language constructs and source-permitted packages.
- **Prerequisites:** Arrays/slices, structs, functions, numeric operations and recursion as relevant.
- **Learning outcome:** Demonstrate correctness for normal and boundary cases, explain invariants and complexity, and meet the exact task API.
- **Estimated difficulty:** Advanced relative to early Piscine material; provisional.

## Learning Resources

- [Go language spec](https://go.dev/ref/spec)
- [Go by Example](https://gobyexample.com/)
- [Go recursion examples](https://gobyexample.com/recursion)
