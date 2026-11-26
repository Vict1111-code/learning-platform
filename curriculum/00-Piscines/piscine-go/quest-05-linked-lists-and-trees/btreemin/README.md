## btreemin

### Instructions

Write a function, `BTreeMin`, that returns the node with the minimum value in the tree given by root

### Expected function

```go
func BTreeMin(root *TreeNode) *TreeNode {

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
	min := piscine.BTreeMin(root)
	fmt.Println(min.Data)
}
```

And its output :

```console
$ go run .
1
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; follow source-level constraints.
- **Skills and concepts:** Finding the leftmost BST node, ordered tree invariants and pointer traversal.
- **Prerequisites:** `btreeinsertdata`, BST ordering and nil pointers.
- **Expected learning outcomes:** Return the minimum-valued node of the provided BST.
- **Validation and edge cases:** Test a singleton, deep left chain and nil root (not explicitly specified).

## Learning Resources

- [Binary search trees](https://en.wikipedia.org/wiki/Binary_search_tree)
- [Tree traversal](https://en.wikipedia.org/wiki/Tree_traversal)
- [Go pointers](https://go.dev/tour/moretypes/1)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
