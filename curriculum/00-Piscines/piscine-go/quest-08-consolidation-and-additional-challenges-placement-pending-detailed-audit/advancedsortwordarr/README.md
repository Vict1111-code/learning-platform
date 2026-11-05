## advancedsortwordarr

### Instructions

Write a function `AdvancedSortWordArr` that sorts a slice of `string`, based on the function `f` passed in parameter.

### Expected function

```go
func AdvancedSortWordArr(a []string, f func(a, b string) int) {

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

	result := []string{"a", "A", "1", "b", "B", "2", "c", "C", "3"}
	piscine.AdvancedSortWordArr(result, piscine.Compare)

	fmt.Println(result)
}
```

And its output :

```console
$ go run .
[1 2 3 A B C a b c]
$
```

### Notions

- [Function literals](https://golang.org/ref/spec#Function_literals)
- [Function declaration](https://golang.org/ref/spec#Function_declarations)
- [Function types](https://golang.org/ref/spec#Function_types)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Write a function AdvancedSortWordArr that sorts a slice of string , based on the function f passed in parameter. 
- **Concepts:** Go integration tasks, command-line behavior, debugging and previously introduced algorithms as required.
- **Tech stack:** Go, standard Go toolchain and terminal.
- **Prerequisites:** Go foundations, functions, strings, arrays, input/output and algorithmic reasoning.
- **Learning outcomes:** Match required behavior, explain error conditions and constraints, and test source examples and edge cases independently.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go documentation](https://go.dev/doc/)
- [Go by Example](https://gobyexample.com/)
- [The Go Programming Language Specification](https://go.dev/ref/spec)
