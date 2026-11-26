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

Return the existing matching node pointer (or nil when none exists).

### Prerequisites

Complete `btreeinsertdata`, understand the `TreeNode` structure and pointer links. For traversal tasks, review the existing `btreeapplyinorder` task as a comparative example.

## Skills, Tech Stack & Concepts

Go structs and pointers, binary-search tree lookup, value comparison, preserving node identity.

### Implementation milestones

1. Interpret the exact published Go function signature and original tree layout.
2. Design your traversal or search with correct nil behavior.
3. Implement without changing the published interface or original examples.
4. Test identity/order and regression cases independently.

### Edge cases and assessment guidance

Check nil root, root hit, left/right descendants, absent key and verify returned pointer is the same node. Duplicate policy remains subject to original tree contract. No public official peer-audit README was found at the conventional `subjects/btreesearchitem/audit/README.md` path; do not claim private assessor behavior.

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Binary search tree](https://en.wikipedia.org/wiki/Binary_search_tree)

### Original source provenance

[Official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/btreesearchitem/README.md). The original statement remains byte-identical above this divider. This supplement is not part of the original task contract.

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
