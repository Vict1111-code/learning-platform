## btreedeletenode

### Instructions

Write a function, `BTreeDeleteNode`, that deletes `node` from the tree given by `root`.

The resulting tree should still follow the binary search tree rules.

### Expected function

```go
func BTreeDeleteNode(root, node *TreeNode) *TreeNode {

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
	node := piscine.BTreeSearchItem(root, "4")
	fmt.Println("Before delete:")
	piscine.BTreeApplyInorder(root, fmt.Println)
	root = piscine.BTreeDeleteNode(root, node)
	fmt.Println("After delete:")
	piscine.BTreeApplyInorder(root, fmt.Println)
}
```

And its output :

```console
$ go run .
Before delete:
1
4
5
7
After delete:
1
5
7
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Advanced (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; follow source-level constraints.
- **Skills and concepts:** BST deletion with zero, one or two children, inorder successor and subtree transplantation.
- **Prerequisites:** `btreetransplant`, `btreemin`, `btreeisbinary`, BST searching and parent links.
- **Expected learning outcomes:** Delete the given node while retaining valid BST ordering and returning the possibly changed root.
- **Validation and edge cases:** Test leaf, single-child, two-child and root deletion; the source example depends on `BTreeSearchItem`, not listed in this quest.

## Learning Resources

- [Binary search trees](https://en.wikipedia.org/wiki/Binary_search_tree)
- [Tree traversal](https://en.wikipedia.org/wiki/Tree_traversal)
- [Go pointers](https://go.dev/tour/moretypes/1)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
