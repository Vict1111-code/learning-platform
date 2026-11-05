## listclear

### Instructions

Write a function `ListClear` that deletes all `nodes` from a linked list `l`.

- Tip: assign the list's pointer to `nil`.

### Expected function and structure

```go
func ListClear(l *List) {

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

type List = piscine.List
type Node = piscine.NodeL

func PrintList(l *List) {
	link := l.Head
	for link != nil {
		fmt.Print(link.Data, " -> ")
		link = link.Next
	}
	fmt.Println(nil)
}

func main() {
	link := &List{}

	piscine.ListPushBack(link, "I")
	piscine.ListPushBack(link, 1)
	piscine.ListPushBack(link, "something")
	piscine.ListPushBack(link, 2)

	fmt.Println("------list------")
	PrintList(link)
	piscine.ListClear(link)
	fmt.Println("------updated list------")
	PrintList(link)
}
```

And its output :

```console
$ go run .
------list------
I -> 1 -> something -> 2 -> <nil>
------updated list------
<nil>
$
```

---

## Skills, Tech Stack & Concepts

- **Task requirements in focus:** Write a function ListClear that deletes all nodes from a linked list l . - Tip: assign the list's pointer to nil .
- **Core concepts:** linked-list traversal, node mutation, ownership and pointer safety.
- **Tech stack:** Go, structs, pointers and functions, terminal.
- **Prerequisites:** Struct types, pointers, recursion, loops, data structure invariants.
- **Expected learning:** Preserve valid links and ordering in a structure, implement the requested traversal or mutation, test empty and one-node cases and explain time/space complexity.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go methods and interfaces](https://go.dev/tour/methods/1)
- [Effective Go](https://go.dev/doc/effective_go)
