## printnbr

### Instructions

Write a function that prints an `int` passed in parameter.
All possible values of type `int` have to go through.
You cannot convert to `int64`.

### Expected function

```go
func PrintNbr(n int) {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import (
	"piscine"

	"github.com/01-edu/z01"
)

func main() {
	piscine.PrintNbr(-123)
	piscine.PrintNbr(0)
	piscine.PrintNbr(123)
	z01.PrintRune('\n')
}
```

And its output :

```console
$ go run .
-1230123
$
```

### Notions

- [01-edu/z01](https://github.com/01-edu/z01)
- [numeric types](https://golang.org/ref/spec#Numeric_types)

---

## Skills, Tech Stack & Concepts

- **Task objective:** Write a function that prints an int passed in parameter. All possible values of type int have to go through. You cannot convert to int64 . 
- **Concepts:** integer arithmetic, output formatting, digits and numeric validation.
- **Tech stack:** Go, terminal, relevant Go standard packages or source-specified libraries.
- **Prerequisites:** Basic Go declarations, loops and functions; previous quest exercises where applicable.
- **Learning outcome:** Implement the requested function/program, test normal and edge cases, explain type and control-flow decisions, and analyze complexity for algorithms.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Topic documentation](https://go.dev/tour/basics/16)
- [Go language specification](https://go.dev/ref/spec)
- [Go by Example](https://gobyexample.com/)
