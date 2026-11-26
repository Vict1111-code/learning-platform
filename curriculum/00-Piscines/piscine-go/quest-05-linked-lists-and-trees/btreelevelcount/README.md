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

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go compiler and terminal; follow source-level constraints.
- **Skills and concepts:** Computing tree height in levels, recursive subtree heights and nil base cases.
- **Prerequisites:** `btreeinsertdata`, recursion and tree traversal.
- **Expected learning outcomes:** Return the number of levels, counting the root level as 1 per the supplied example.
- **Validation and edge cases:** Test nil tree, singleton, balanced and skewed trees.

## Learning Resources

- [Binary search trees](https://en.wikipedia.org/wiki/Binary_search_tree)
- [Tree traversal](https://en.wikipedia.org/wiki/Tree_traversal)
- [Go pointers](https://go.dev/tour/moretypes/1)

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
