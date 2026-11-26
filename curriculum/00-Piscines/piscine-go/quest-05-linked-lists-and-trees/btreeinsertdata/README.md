## btreeinsertdata

### Instructions

Write a function that inserts new data in a `binary search tree` following the special properties of a `binary search trees`.

The nodes must be defined as follows :

### Notions

- [binary search trees](https://en.wikipedia.org/wiki/Binary_search_tree)

### Expected function

```go
type TreeNode struct {
	Left, Right, Parent *TreeNode
	Data                 string
}

func BTreeInsertData(root *TreeNode, data string) *TreeNode {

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
	fmt.Println(root.Left.Data)
	fmt.Println(root.Data)
	fmt.Println(root.Right.Left.Data)
	fmt.Println(root.Right.Data)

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
- **Skills and concepts:** Binary search tree ordering, string comparisons, left/right child pointers and parent pointer maintenance.
- **Prerequisites:** Structs, recursion or iteration, `listfind` and pointer links.
- **Expected learning outcomes:** Insert data respecting binary-search-tree ordering, including the supplied `Parent` field.
- **Validation and edge cases:** Test empty tree, left/right insertions, deeper insertions and duplicates (duplicate placement is not specified).

## Learning Resources

- [A Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [Go specification — Pointer types](https://go.dev/ref/spec#Pointer_types)
- [Tree traversal — reference](https://en.wikipedia.org/wiki/Tree_traversal)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
