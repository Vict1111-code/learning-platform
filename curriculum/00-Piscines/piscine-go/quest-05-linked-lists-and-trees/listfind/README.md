## listfind

### Instructions

Write a function `ListFind` that returns the address of the data interface of the first node in the list `l` that is determined to be equal to `ref` by the function `CompStr`.

- For this exercise the function `CompStr` must be used.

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

func CompStr(a, b interface{}) bool {
	return a == b
}

func ListFind(l *List, ref interface{}, comp func(a, b interface{}) bool) *interface{} {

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
	piscine.ListPushBack(link, "hello1")
	piscine.ListPushBack(link, "hello2")
	piscine.ListPushBack(link, "hello3")

	found := piscine.ListFind(link, interface{}("hello2"), piscine.CompStr)

	fmt.Println(found)
	fmt.Println(*found)
}
```

And its output :

```console
$ go run .
0xc42000a0a0
hello2
$
```

### Note

- The address may be different in each execution of the program.

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Go, Go compiler and terminal; follow the original exercise restrictions.
- **Skills and concepts:** Linear search with a comparator callback, pointers to interface fields and no-match handling.
- **Prerequisites:** `listforeach`, `listat`, interfaces and pointer returns.
- **Expected learning outcomes:** Return the address of the first matching node's `Data` field using the supplied comparison function.
- **Validation and edge cases:** Test first/middle/last matches and missing matches. Pointer addresses differ between executions.

## Learning Resources

- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go specification — Struct types](https://go.dev/ref/spec#Struct_types)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
