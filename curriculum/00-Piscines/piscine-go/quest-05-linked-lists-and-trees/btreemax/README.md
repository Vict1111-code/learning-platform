## btreemax

### Instructions

Write a function, `BTreeMax`, that returns the node with the maximum value in the tree given by `root`.

### Expected function

```go
func BTreeMax(root *TreeNode) *TreeNode {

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
	max := piscine.BTreeMax(root)
	fmt.Println(max.Data)
}
```

And its output :

```console
$ go run .
7
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; follow source-level constraints.
- **Skills and concepts:** Finding the rightmost BST node and using ordering invariants.
- **Prerequisites:** `btreemin`, `btreeinsertdata` and pointer traversal.
- **Expected learning outcomes:** Return the maximum-valued BST node.
- **Validation and edge cases:** Test singleton, deep right chain and nil root (not explicitly specified).

## Learning Resources

- [Binary search trees](https://en.wikipedia.org/wiki/Binary_search_tree)
- [Tree traversal](https://en.wikipedia.org/wiki/Tree_traversal)
- [Go pointers](https://go.dev/tour/moretypes/1)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
