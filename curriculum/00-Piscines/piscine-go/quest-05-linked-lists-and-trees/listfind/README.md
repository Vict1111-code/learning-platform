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

- **Task focus:** Write a function ListFind that returns the address of the data interface of the first node in the list l that is determined to be equal to ref by the function CompStr . - For this exercise the function CompStr must be used.
- **Concepts:** tree and list algorithms, recursion, structural invariants, pointer updates.
- **Tech stack:** Go compiler, terminal, standard language constructs and source-permitted packages.
- **Prerequisites:** Arrays/slices, structs, functions, numeric operations and recursion as relevant.
- **Learning outcome:** Demonstrate correctness for normal and boundary cases, explain invariants and complexity, and meet the exact task API.
- **Estimated difficulty:** Advanced relative to early Piscine material; provisional.

## Learning Resources

- [Go language spec](https://go.dev/ref/spec)
- [Go by Example](https://gobyexample.com/)
- [Go recursion examples](https://gobyexample.com/recursion)
