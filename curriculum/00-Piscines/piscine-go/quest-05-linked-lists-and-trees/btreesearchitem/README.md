## btreesearchitem

### Instructions

Write a function that returns the `TreeNode` with a `data` field equal to `elem` if it exists in the tree, otherwise return `nil`.

### Expected function

```go
func BTreeSearchItem(root *TreeNode, elem string) *TreeNode {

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
	selected := piscine.BTreeSearchItem(root, "7")
	fmt.Print("Item selected -> ")
	if selected != nil {
		fmt.Println(selected.Data)
	} else {
		fmt.Println("nil")
	}

	fmt.Print("Parent of selected item -> ")
	if selected.Parent != nil {
		fmt.Println(selected.Parent.Data)
	} else {
		fmt.Println("nil")
	}

	fmt.Print("Left child of selected item -> ")
	if selected.Left != nil {
		fmt.Println(selected.Left.Data)
	} else {
		fmt.Println("nil")
	}

	fmt.Print("Right child of selected item -> ")
	if selected.Right != nil {
		fmt.Println(selected.Right.Data)
	} else {
		fmt.Println("nil")
	}
}
```

And its output :

```console
$ go run .
Item selected -> 7
Parent of selected item -> 4
Left child of selected item -> 5
Right child of selected item -> nil
$
```


---

## Reconstruction learning guide (editorial addition; original statement above preserved)

**Prerequisite:** `btreeinsertdata` and binary-tree node/link representation. **Skills, Tech Stack & Concepts:** Go pointers, comparison-based tree search, nil-safe recursion/iteration and node identity. **Practice:** test empty tree, missing key, root match, both subtrees and repeated calls; return the existing matching node rather than creating a new one. **Learning Resources:** [Go pointers](https://go.dev/tour/moretypes/1), [binary search trees](https://en.wikipedia.org/wiki/Binary_search_tree).

**Source provenance:** [official original](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/btreesearchitem/README.md), Git blob `a364f57a5207d0f9eed2f5e19816539bd3e62211`. This addition does not change the assessed function signature or provide a solution. No public `audit/README.md` has been verified for this subject.
