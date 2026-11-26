## btreeapplybylevel

### Instructions

Write a function, `BTreeApplyByLevel`, that applies the function given by `f`, to each node of the tree given by `root`.

### Expected function

```go
func BTreeApplyByLevel(root *TreeNode, f func(...interface{}) (int, error))  {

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
	piscine.BTreeApplyByLevel(root, fmt.Println)
}
```

And its output :

```console
$ go run .
4
1
7
5
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate–Advanced (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; respect source constraints.
- **Skills and concepts:** Breadth-first traversal, queue behavior, ordering across tree levels and callbacks.
- **Prerequisites:** `btreeinsertdata`, slices as a queue and breadth-first iteration.
- **Expected learning outcomes:** Visit nodes level by level, left-to-right, using the provided callback.
- **Validation and edge cases:** Check nil root, skewed tree and the source example's level order.

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [Go specification — Pointer types](https://go.dev/ref/spec#Pointer_types)
- [Tree traversal — reference](https://en.wikipedia.org/wiki/Tree_traversal)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
