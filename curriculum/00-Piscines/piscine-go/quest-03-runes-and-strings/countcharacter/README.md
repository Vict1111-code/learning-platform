## count-character

### Instructions

write a function that takes a string and a character as arguments and returns the number of times the character appears in the string.

- if the character is not in the string return 0
- if the string is empty return 0

### Expected Function

```go
func CountChar(str string, c rune) int {
    ...
}
```

### Usage

Here is a possible program to test your function:

```go
package main

import (
	"fmt"
)

func main() {
	fmt.Println(CountChar("Hello World", 'l'))
	fmt.Println(CountChar("5  balloons", 5))
	fmt.Println(CountChar("   ", ' '))
	fmt.Println(CountChar("The 7 deadly sins", '7'))
}

```

And its output :

```console
$ go run .
3
0
3
1
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete the introductory Go exercises on variables, functions, control flow and the relevant strings, runes or slices topic. Read the original function signature before choosing an approach.

## Skills, Tech Stack & Concepts

Go, function contracts, iteration, boundary conditions, algorithmic reasoning and testing. **Subject focus:** Count occurrences of a rune; distinguish rune literals from integers, and byte versus rune iteration.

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

[Original official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/countcharacter/README.md); source Git blob SHA-1 `24f5c6c9d9039a7a5f7638122b9aca5df317c03d`. This independent editorial guide is not an official audit.

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
