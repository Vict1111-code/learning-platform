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

- **Task requirements in focus:** Write a function that inserts new data in a binary search tree following the special properties of a binary search trees . The nodes must be defined as follows :
- **Core concepts:** binary-tree invariants, recursion and structural relationships.
- **Tech stack:** Go, structs, pointers and functions, terminal.
- **Prerequisites:** Struct types, pointers, recursion, loops, data structure invariants.
- **Expected learning:** Preserve valid links and ordering in a structure, implement the requested traversal or mutation, test empty and one-node cases and explain time/space complexity.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go methods and interfaces](https://go.dev/tour/methods/1)
- [Effective Go](https://go.dev/doc/effective_go)
