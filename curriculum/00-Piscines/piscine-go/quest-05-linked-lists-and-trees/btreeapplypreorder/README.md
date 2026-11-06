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

**Prerequisite:** binary-tree node structure, insertion and preorder traversal. **Skills, Tech Stack & Concepts:** Go pointers, recursion, tree traversal, callback functions and deterministic visit order. **Practice:** check empty root, one-node tree, balanced and skewed trees; ensure parent before each child and callback once per node. **Learning Resources:** [Go functions](https://go.dev/ref/spec#Function_types), [tree traversal](https://en.wikipedia.org/wiki/Tree_traversal).

**Source provenance:** [official original](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/btreeapplypreorder/README.md), Git blob `5c9f154a68298d1bc8ecc5b501603d4123be6556`. This addition does not change the assessed function signature or provide a solution. No public `audit/README.md` has been verified for this subject.
