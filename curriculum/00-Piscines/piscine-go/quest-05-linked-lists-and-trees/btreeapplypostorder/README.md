## btreeapplypostorder

### Instructions

Write a function that applies a given function `f`, to each element in the tree using a postorder walk.

### Notions

- [Tree Traversal](https://en.wikipedia.org/wiki/Tree_traversal)

### Expected function

```go
func BTreeApplyPostorder(root *TreeNode, f func(...interface{}) (int, error)) {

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
	piscine.BTreeApplyPostorder(root, fmt.Println)

}
```

And its output :

```console
$ go run .
1
5
7
4
$
```


---

## Reconstruction learning guide (editorial addition; original statement above preserved)

Visit descendants before their parent (left–right–root).

### Prerequisites

Complete `btreeinsertdata`, understand the `TreeNode` structure and pointer links. For traversal tasks, review the existing `btreeapplyinorder` task as a comparative example.

## Skills, Tech Stack & Concepts

Go pointer traversal, recursive call stacks, higher-order functions and callback order.

### Implementation milestones

1. Interpret the exact published Go function signature and original tree layout.
2. Design your traversal or search with correct nil behavior.
3. Implement without changing the published interface or original examples.
4. Test identity/order and regression cases independently.

### Edge cases and assessment guidance

Empty tree makes no callback; leaf called once; ensure left subtree then right subtree then parent; check unbalanced trees. No public official peer-audit README was found at the conventional `subjects/btreeapplypostorder/audit/README.md` path; do not claim private assessor behavior.

## Learning Resources

- [Go function types](https://go.dev/ref/spec#Function_types)
- [Tree traversal](https://en.wikipedia.org/wiki/Tree_traversal)

### Original source provenance

[Official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/btreeapplypostorder/README.md). The original statement remains byte-identical above this divider. This supplement is not part of the original task contract.

---

**Navigation:** [↑ Quest 5](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
