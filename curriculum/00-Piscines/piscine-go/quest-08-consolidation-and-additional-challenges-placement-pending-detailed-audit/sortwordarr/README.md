## sortwordarr

### Instructions

Write a function `SortWordArr` that sorts by `ascii` (in ascending order) a `string` slice.

### Expected function

```go
func SortWordArr(a []string) {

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
	piscine.SortWordArr(result)

	fmt.Println(result)
}
```

And its output :

```console
$ go run .
[1 2 3 A B C a b c]
$
```

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Write a function SortWordArr that sorts by ascii (in ascending order) a string slice. 
- **Concepts:** Go integration tasks, command-line behavior, debugging and previously introduced algorithms as required.
- **Tech stack:** Go, standard Go toolchain and terminal.
- **Prerequisites:** Go foundations, functions, strings, arrays, input/output and algorithmic reasoning.
- **Learning outcomes:** Match required behavior, explain error conditions and constraints, and test source examples and edge cases independently.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go documentation](https://go.dev/doc/)
- [Go by Example](https://gobyexample.com/)
- [The Go Programming Language Specification](https://go.dev/ref/spec)
