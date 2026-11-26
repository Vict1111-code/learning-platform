## listpushback

### Instructions

Write a function `ListPushBack` that inserts a new element `NodeL` at the end of the list `l` while using the structure `List`.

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

func ListPushBack(l *List, data interface{}) {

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

	piscine.ListPushBack(link, "Hello")
	piscine.ListPushBack(link, "man")
	piscine.ListPushBack(link, "how are you")

	for link.Head != nil {
		fmt.Println(link.Head.Data)
		link.Head = link.Head.Next
	}
}
```

And its output :

```console
$ go run .
Hello
man
how are you
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go, Go compiler and terminal; use only source-permitted packages.
- **Skills and concepts:** Tail insertion, node links, head/tail tracking and constant-time tail access.
- **Prerequisites:** `listpushfront`, structs, pointers and `nil`.
- **Expected learning outcomes:** Append nodes preserving their insertion order and correct head/tail values.
- **Validation and edge cases:** Test empty, singleton and multiple-element lists.

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
