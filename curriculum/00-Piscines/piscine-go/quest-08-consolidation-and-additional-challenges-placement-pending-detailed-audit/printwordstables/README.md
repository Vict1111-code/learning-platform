## printwordstables

### Instructions

Write a function that receives a `string slice` and prints each element of the slice in a seperate line.

### Expected function

```go
func PrintWordsTables(a []string) {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import "piscine"

func main() {
	a := piscine.SplitWhiteSpaces("Hello how are you?")
	piscine.PrintWordsTables(a)
}
```

And its output :

```console
$ go run .
Hello
how
are
you?
$
```

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Write a function that receives a string slice and prints each element of the slice in a seperate line. 
- **Concepts:** Go integration tasks, command-line behavior, debugging and previously introduced algorithms as required.
- **Tech stack:** Go, standard Go toolchain and terminal.
- **Prerequisites:** Go foundations, functions, strings, arrays, input/output and algorithmic reasoning.
- **Learning outcomes:** Match required behavior, explain error conditions and constraints, and test source examples and edge cases independently.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go documentation](https://go.dev/doc/)
- [Go by Example](https://gobyexample.com/)
- [The Go Programming Language Specification](https://go.dev/ref/spec)
