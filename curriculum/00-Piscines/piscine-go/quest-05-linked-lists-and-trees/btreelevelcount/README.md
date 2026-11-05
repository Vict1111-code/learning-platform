## btreelevelcount

### Instructions

Write a function, `BTreeLevelCount`, that returns the number of levels of the binary tree (height of the tree)

### Expected function

```go
func BTreeLevelCount(root *TreeNode) int {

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
	fmt.Println(piscine.BTreeLevelCount(root))
}
```

And its output :

```console
$ go run .
3
$
```

---

## Skills, Tech Stack & Concepts

- **Task requirements in focus:** Write a function, BTreeLevelCount , that returns the number of levels of the binary tree (height of the tree)
- **Core concepts:** binary-tree invariants, recursion and structural relationships.
- **Tech stack:** Go, structs, pointers and functions, terminal.
- **Prerequisites:** Struct types, pointers, recursion, loops, data structure invariants.
- **Expected learning:** Preserve valid links and ordering in a structure, implement the requested traversal or mutation, test empty and one-node cases and explain time/space complexity.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go methods and interfaces](https://go.dev/tour/methods/1)
- [Effective Go](https://go.dev/doc/effective_go)
