## btreeapplypreorder

### Instructions

Write a function that applies a given function `f` to each element in the tree using a preorder walk.

### Notions

- [Tree Traversal](https://en.wikipedia.org/wiki/Tree_traversal)

### Expected function

```go
func BTreeApplyPreorder(root *TreeNode, f func(...interface{}) (int, error)) {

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
	piscine.BTreeApplyPreorder(root, fmt.Println)

}
```

And its output :

```console
$ go run .
4
1
7
5
$
```


---

## Reconstruction learning guide (editorial addition; original statement above preserved)

Visit each node before exploring its descendants (root–left–right).

### Prerequisites

Complete `btreeinsertdata`, understand the `TreeNode` structure and pointer links. For traversal tasks, review the existing `btreeapplyinorder` task as a comparative example.

## Skills, Tech Stack & Concepts

Go pointers, recursive tree traversal, callback function signatures, ordered side effects.

### Implementation milestones

1. Interpret the exact published Go function signature and original tree layout.
2. Design your traversal or search with correct nil behavior.
3. Implement without changing the published interface or original examples.
4. Test identity/order and regression cases independently.

### Edge cases and assessment guidance

Empty tree should not call the callback; singleton calls it once; multi-node examples follow root-left-right order. Keep the original callback signature. No public official peer-audit README was found at the conventional `subjects/btreeapplypreorder/audit/README.md` path; do not claim private assessor behavior.

## Learning Resources

- [Go function types](https://go.dev/ref/spec#Function_types)
- [Tree traversal](https://en.wikipedia.org/wiki/Tree_traversal)

### Original source provenance

[Official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/btreeapplypreorder/README.md). The original statement remains byte-identical above this divider. This supplement is not part of the original task contract.

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
