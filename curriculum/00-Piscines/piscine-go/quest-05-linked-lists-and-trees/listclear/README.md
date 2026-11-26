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

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go, Go compiler and terminal; follow the original exercise restrictions.
- **Skills and concepts:** Clearing linked-list references, head/tail invariants and garbage collection reachability.
- **Prerequisites:** `listpushback`, `nil` pointers and the `List` structure.
- **Expected learning outcomes:** Leave the list empty and safe for subsequent insertions.
- **Validation and edge cases:** Test clearing empty and populated lists, then inserting again.

## Learning Resources

- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go specification — Struct types](https://go.dev/ref/spec#Struct_types)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
