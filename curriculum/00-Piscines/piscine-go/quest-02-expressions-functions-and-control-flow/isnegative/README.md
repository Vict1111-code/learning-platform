## isnegative

### Instructions

Write a function that prints `'T'` (true) on a single line if the `int` passed as parameter is negative, otherwise it prints `'F'` (false).

### Expected function

```go
func IsNegative(nb int) {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import "piscine"

func main() {
	piscine.IsNegative(1)
	piscine.IsNegative(0)
	piscine.IsNegative(-1)
}
```

And its output :

```console
$ go run .
F
F
T
$
```

### Notions

- [01-edu/z01](https://github.com/01-edu/z01)

---

## Skills, Tech Stack & Concepts

- **Task objective:** Write a function that prints 'T' (true) on a single line if the int passed as parameter is negative, otherwise it prints 'F' (false). 
- **Concepts:** functions, conditionals and flow control.
- **Tech stack:** Go, terminal, relevant Go standard packages or source-specified libraries.
- **Prerequisites:** Basic Go declarations, loops and functions; previous quest exercises where applicable.
- **Learning outcome:** Implement the requested function/program, test normal and edge cases, explain type and control-flow decisions, and analyze complexity for algorithms.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Topic documentation](https://go.dev/tour/basics/16)
- [Go language specification](https://go.dev/ref/spec)
- [Go by Example](https://gobyexample.com/)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
