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

- **Estimated difficulty:** Intermediate (editorial).
- **Tech stack:** Go, Go compiler, terminal and source-permitted output packages.
- **Skills and concepts:** Integer-to-decimal output, sign handling, digit extraction and minimum-int overflow avoidance.
- **Prerequisites:** `printdigits`, loops, integer division/remainder, negative numbers and rune output.
- **Expected learning outcomes:** Print any Go `int`, including the minimum representable value, without converting to `int64`.
- **Validation and edge cases:** Test zero, positive, negative, maximum and minimum `int`; ensure no unexpected newline and respect the no-`int64` constraint.

## Learning Resources

- [Go numeric types](https://go.dev/ref/spec#Numeric_types)
- [Go integer overflow](https://go.dev/ref/spec#Integer_overflow)
- [01edu z01](https://github.com/01-edu/z01)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
