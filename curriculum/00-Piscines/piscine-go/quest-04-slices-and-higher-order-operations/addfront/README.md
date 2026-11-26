## addfront

### Instructions

Write a function that takes a string and a slice of strings, this function will return a new slice of string with the given string prepended
- If the given string is empty you only need to return the given slice

### Expected function 

```go
func AddFront(s string, slice []string) []string {
    // your code here
}
```

### Usage

Here is a possible program to test your function:

```go
package main

import "fmt"

func main() {
    fmt.Println(AddFront("Hello", []string{"world"}))
    fmt.Println(AddFront("Hello", []string{"world", "!"}))
    fmt.Println(AddFront("Hello", []string{}))
}
```

and the output should be:

```console
$ go run .
[Hello world]
[Hello world !]
[Hello]
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete the introductory Go exercises on variables, functions, control flow and the relevant strings, runes or slices topic. Read the original function signature before choosing an approach.

## Skills, Tech Stack & Concepts

Go, function contracts, iteration, boundary conditions, algorithmic reasoning and testing. **Subject focus:** Prepend a string to a slice; consider empty input and allocation/aliasing semantics.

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

[Original official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/addfront/README.md); source Git blob SHA-1 `93bccde814fa0be7343e24ee733ca9ca9251d054`. This independent editorial guide is not an official audit.

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
