## basicatoi2

### Instructions

- Write a function that simulates the behaviour of the `Atoi` function in Go. `Atoi` transforms a number defined as a `string` in a number defined as an `int`.

- `Atoi` returns `0` if the `string` is not considered as a valid number. For this exercise **non-valid `string` chains will be tested**. Some will contain non-digits characters.

- For this exercise the handling of the signs `+` or `-` does not have to be taken into account.

- This function will **only** have to return the `int`. For this exercise the `error` return of `Atoi` is not required.

### Expected function

```go
func BasicAtoi2(s string) int {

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
	fmt.Println(piscine.BasicAtoi2("12345"))
	fmt.Println(piscine.BasicAtoi2("0000000012345"))
	fmt.Println(piscine.BasicAtoi2("012 345"))
	fmt.Println(piscine.BasicAtoi2("Hello World!"))
}
```

And its output :

```console
$ go run .
12345
12345
0
0
$
```

### Notions

- [strconv/Atoi](https://golang.org/pkg/strconv/#Atoi)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** Decimal digit recognition, input validation, early returns, accumulator updates and malformed input handling.
- **Prerequisites:** `basicatoi`, `if` conditions, string traversal and integer arithmetic.
- **Expected learning outcomes:** Convert valid unsigned decimal strings and return 0 when a non-digit appears, without parsing signs.
- **Validation and edge cases:** Exercise the supplied numeric, whitespace-containing and alphabetic cases; also test leading zeros and mixed alphanumeric input.

## Learning Resources

- [strconv.Atoi API reference](https://pkg.go.dev/strconv#Atoi)
- [Go specification — For statements](https://go.dev/ref/spec#For_statements)
- [Go by Example — Strings and Runes](https://gobyexample.com/strings-and-runes)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
