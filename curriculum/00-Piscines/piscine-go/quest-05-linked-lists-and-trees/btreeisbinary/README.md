## btreeisbinary

### Instructions

Write a function, `BTreeIsBinary`, that returns `true` only if the tree given by `root` follows the binary search tree [properties](https://en.wikipedia.org/wiki/Binary_search_tree#Definition).

### Expected function

```go
func BTreeIsBinary(root *TreeNode) bool {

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
	fmt.Println(piscine.BTreeIsBinary(root))
}
```

And its output :

```console
$ go run .
true
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Advanced (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; follow source-level constraints.
- **Skills and concepts:** Validating BST ordering across entire subtrees, ancestor bounds and recursive invariants.
- **Prerequisites:** `btreeinsertdata`, `btreemin`, `btreemax` and recursive traversal.
- **Expected learning outcomes:** Return true only when the whole tree respects BST ordering, not just each parent-child pair.
- **Validation and edge cases:** Test valid tree, deep misplaced descendant and duplicate data; the source does not specify how equal keys should be handled.

## Learning Resources

- [Binary search trees](https://en.wikipedia.org/wiki/Binary_search_tree)
- [Tree traversal](https://en.wikipedia.org/wiki/Tree_traversal)
- [Go pointers](https://go.dev/tour/moretypes/1)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
