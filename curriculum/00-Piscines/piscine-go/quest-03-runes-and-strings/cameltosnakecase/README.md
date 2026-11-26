## cameltosnakecase

### Instructions

Write a function that converts a `string` from `camelCase` to `snake_case`.

- If the `string` is empty, return an empty `string`.
- If the `string` is not `camelCase`, return the `string` unchanged.
- If the `string` is `camelCase`, return the `snake_case` version of the `string`.

For this exercise you need to know that `camelCase` has two different writing alternatives that will be accepted:

- lowerCamelCase
- UpperCamelCase

Rules for writing in `camelCase`:

- The word does not end on a capitalized letter (CamelCasE).
- No two capitalized letters shall follow directly each other (CamelCAse).
- Numbers or punctuation are not allowed in the word anywhere (camelCase1).

### Expected function

```go
func CamelToSnakeCase(s string) string{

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
	fmt.Println(CamelToSnakeCase("HelloWorld"))
	fmt.Println(CamelToSnakeCase("helloWorld"))
	fmt.Println(CamelToSnakeCase("camelCase"))
	fmt.Println(CamelToSnakeCase("CAMELtoSnackCASE"))
	fmt.Println(CamelToSnakeCase("camelToSnakeCase"))
	fmt.Println(CamelToSnakeCase("hey2"))
}
```

And its output:

```console
$ go run .
Hello_World
hello_World
camel_Case
CAMELtoSnackCASE
camel_To_Snake_Case
hey2
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete the introductory Go exercises on variables, functions, control flow and the relevant strings, runes or slices topic. Read the original function signature before choosing an approach.

## Skills, Tech Stack & Concepts

Go, function contracts, iteration, boundary conditions, algorithmic reasoning and testing. **Subject focus:** Validate camel-case constraints before converting; retain unchanged invalid inputs.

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

[Original official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/cameltosnakecase/README.md); source Git blob SHA-1 `a89d85d15172c3e3973b56eed04102ef359011f1`. This independent editorial guide is not an official audit.

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
