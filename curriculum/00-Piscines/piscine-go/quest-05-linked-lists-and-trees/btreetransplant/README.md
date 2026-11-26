## btreetransplant

### Instructions

In order to move subtrees around within the binary search tree, write a function, `BTreeTransplant`, which replaces the subtree started by `node` with the node `rplc` in the tree given by `root`.

### Expected function

```go
func BTreeTransplant(root, node, rplc *TreeNode) *TreeNode {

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
	node := piscine.BTreeSearchItem(root, "1")
	rplc := &piscine.TreeNode{Data: "3"}
	root = piscine.BTreeTransplant(root, node, rplc)
	piscine.BTreeApplyInorder(root, fmt.Println)
}
```

And its output :

```console
$ go run .
3
4
5
7
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Advanced (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; follow source-level constraints.
- **Skills and concepts:** Replacing a subtree, updating its parent's child pointer, replacement parent, and possible root.
- **Prerequisites:** `btreeinsertdata`, `btreemin`, parent pointers and searching nodes in a BST.
- **Expected learning outcomes:** Replace the subtree rooted at `node` with `rplc` and return the resulting root.
- **Validation and edge cases:** Test replacing root, left/right child and replacement nil. The example refers to `BTreeSearchItem`, which is absent from the Quest 05 roadmap; treat search as an explicit supplementary prerequisite.

## Learning Resources

- [Binary search trees](https://en.wikipedia.org/wiki/Binary_search_tree)
- [Tree traversal](https://en.wikipedia.org/wiki/Tree_traversal)
- [Go pointers](https://go.dev/tour/moretypes/1)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
