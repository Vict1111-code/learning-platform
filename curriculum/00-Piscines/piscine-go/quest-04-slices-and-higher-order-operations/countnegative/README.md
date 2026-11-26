## count-negative

### Instructions 

Write a function that takes an array of integers and returns the number of negative numbers in the array.
- If the array is empty, the function should return `0`.

### Expected function 
```go 
func CountNegative(numbers []int) int {
    // your code here
}
```

### Usage 

Here is a possible program to test your function:

```go
package main 

import "fmt"

func main(){
    fmt.Println(CountNegative([]int{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}))
    fmt.Println(CountNegative([]int{-1, -2, -3, -4, -5, -6, -7, -8, -9, -10}))
    fmt.Println(CountNegative([]int{}))
    fmt.Println(CountNegative([]int{-1,2,0,-3}))
}
```

and the output should be:

```console
$ go run . 
0
10
0
2
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete the introductory Go exercises on variables, functions, control flow and the relevant strings, runes or slices topic. Read the original function signature before choosing an approach.

## Skills, Tech Stack & Concepts

Go, function contracts, iteration, boundary conditions, algorithmic reasoning and testing. **Subject focus:** Count negative integers in a slice; test empty, zero and mixed-sign inputs.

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

[Original official statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/countnegative/README.md); source Git blob SHA-1 `ceefe0d0e458ead7170e096d9541fb48492cf172`. This independent editorial guide is not an official audit.

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
