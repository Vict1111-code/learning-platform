## btreeapplyinorder

### Instructions

Write a function that applies a given function `f`, **in order**, to each element in the tree.

### Notions

- [Tree Traversal](https://en.wikipedia.org/wiki/Tree_traversal)

### Expected function

```go
func BTreeApplyInorder(root *TreeNode, f func(...interface{}) (int, error)) {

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
	root := &piscine.TreeNode{Data: "4"}
	piscine.BTreeInsertData(root, "1")
	piscine.BTreeInsertData(root, "7")
	piscine.BTreeInsertData(root, "5")
	piscine.BTreeApplyInorder(root, fmt.Println)

}
```

And its output :

```console
$ go run .
1
4
5
7
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; respect source constraints.
- **Skills and concepts:** Left-root-right traversal, recursion and variadic callback signature `func(...interface{}) (int,error)`.
- **Prerequisites:** `btreeinsertdata`, recursive functions and callbacks.
- **Expected learning outcomes:** Visit each node in in-order sequence and invoke `f` as instructed.
- **Validation and edge cases:** Test nil root, singleton and balanced/unbalanced trees; preserve left-root-right order.

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [Go specification — Pointer types](https://go.dev/ref/spec#Pointer_types)
- [Tree traversal — reference](https://en.wikipedia.org/wiki/Tree_traversal)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
