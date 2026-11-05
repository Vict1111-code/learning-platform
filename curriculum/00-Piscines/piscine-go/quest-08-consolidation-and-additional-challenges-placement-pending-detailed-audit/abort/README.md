## abort

### Instructions

Write a function that returns the median of five `int` arguments.

### Expected function

```go
func Abort(a, b, c, d, e int) int {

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
	middle := piscine.Abort(2, 3, 8, 5, 7)
	fmt.Println(middle)
}
```

And its output :

```console
$ go run .
5
$
```

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Write a function that returns the median of five int arguments. 
- **Concepts:** Go integration tasks, command-line behavior, debugging and previously introduced algorithms as required.
- **Tech stack:** Go, standard Go toolchain and terminal.
- **Prerequisites:** Go foundations, functions, strings, arrays, input/output and algorithmic reasoning.
- **Learning outcomes:** Match required behavior, explain error conditions and constraints, and test source examples and edge cases independently.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go documentation](https://go.dev/doc/)
- [Go by Example](https://gobyexample.com/)
- [The Go Programming Language Specification](https://go.dev/ref/spec)
