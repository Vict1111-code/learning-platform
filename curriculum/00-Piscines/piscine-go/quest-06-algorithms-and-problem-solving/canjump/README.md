## Can Jump

Given an array of non-negative integers representing the number of steps you can take forward from each position, implement the function `CanJump()` which takes a slice of unsigned integers `[]uint` as input and returns a `boolean` value. This function should determine if it's possible to reach and stay at the last index of the array starting from the first index, based on the steps you need to advance. Be aware that:

- Each value represents the exact number of steps you must take forward from that position.
- The function should return `true` if it's possible to reach and stay at the last index without stepping out of the array, and `false` otherwise.
- If the input has only one element, that is the last position in the array so the function will return `true` but if the array is empty it returns `false`.

Let's take the example array input := []uint{2, 3, 1, 1, 4}.

```console

Position: 0  1  2  3  4
Steps:    2  3  1  1  4
          ^

// Starting from position 0, you have 2 steps to move forward. This means you will move to positions 2.

Position: 0  1  2  3  4
Steps:    2  3  1  1  4
                ^

// From position 2, you have 1 step, so you will move to position 3.

Position: 0  1  2  3  4
Steps:    2  3  1  1  4
                   ^

// Finally, from position 3, you have 1 step to reach the last index at position 4 confirming that it's possible so the output will be "True".

Position: 0  1  2  3  4
Steps:    2  3  1  1  4
                      ^
```

### Usage

Here is a possible program to test your function:

```go
package main

import (
	"fmt"
	"piscine"
)

func main() {
	input1 := []uint{2, 3, 1, 1, 4}
	fmt.Println(piscine.CanJump(input1))

	input2 := []uint{3, 2, 1, 0, 4}
	fmt.Println(piscine.CanJump(input2))

	input3 := []uint{0}
	fmt.Println(piscine.CanJump(input3))
}
```

And its output :

```console
$ go run .
true
false
true
$
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete the introductory Go exercises on variables, functions, control flow and the relevant strings, runes or slices topic. Read the original function signature before choosing an approach.

## Skills, Tech Stack & Concepts

Go, function contracts, iteration, boundary conditions, algorithmic reasoning and testing. **Subject focus:** Analyze deterministic exact-step forward movement, not the interchangeable max-jump problem.

### Implementation checkpoints

1. Read and preserve the exact original API and any unusual input/output rules.
2. Identify the valid and invalid input classes and construct a small edge-case table.
3. Implement independently without modifying the original source contract.
4. Test against original examples and additional edge cases; describe time and space complexity.

### Assessment and edge-case notes

No claim is made here about private graders or hidden test cases. The source statement is authoritative. Compare any example inconsistencies carefully without editing the original.

## Learning Resources

- [Go language specification](https://go.dev/ref/spec)
- [A Tour of Go — basics and methods](https://go.dev/tour/list)
- [Go testing package](https://pkg.go.dev/testing)

### Provenance

[Original official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/canjump/README.md); source Git blob SHA-1 `604d584acb738bfb938e5ac7f8c2079494e9357d`. This independent editorial guide is not an official audit.

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
