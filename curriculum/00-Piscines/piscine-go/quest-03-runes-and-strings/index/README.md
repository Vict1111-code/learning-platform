## index

### Instructions

Write a function that behaves like the `Index` function.

### Expected function

```go
func Index(s string, toFind string) int {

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
	fmt.Println(piscine.Index("Hello!", "l"))
	fmt.Println(piscine.Index("Salut!", "alu"))
	fmt.Println(piscine.Index("Ola!", "hOl"))
}
```

And its output :

```console
$ go run .
2
1
-1
$
```

### Notions

- [strings/Index](https://golang.org/pkg/strings/#Index)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Write a function that behaves like the Index function.
- **Core concepts:** basic algorithms, pure functions and parameter validation.
- **Tech stack:** Go, source-permitted standard packages, terminal, Git.
- **Prerequisites:** Functions, loops, slices, strings and error/edge-case reasoning as appropriate.
- **Expected outcomes:** Match the exact original contract, handle empty inputs and boundaries, describe algorithmic complexity and validate tests without relying on reference solutions.
- **Difficulty:** Intermediate (provisional).

## Learning Resources

- [Go Tour: slices](https://go.dev/tour/moretypes/7)
- [Go strings and runes](https://go.dev/blog/strings)
- [Go by Example](https://gobyexample.com/)
