## basicatoi

### Instructions

- Write a function that simulates the behaviour of the `Atoi` function in Go. `Atoi` transforms a number defined as a `string` into a number defined as an `int`.

- `Atoi` returns `0` if the `string` is not considered as a valid number. For this exercise **only valid** `string` will be tested. They will only contain one or several digits as characters.

- For this exercise the handling of the signs `+` or `-` does not have to be taken into account.

- This function will **only** have to return the `int`. For this exercise the `error` return of `Atoi` is not required.

### Expected function

```go
func BasicAtoi(s string) int {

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
	fmt.Println(piscine.BasicAtoi("12345"))
	fmt.Println(piscine.BasicAtoi("0000000012345"))
	fmt.Println(piscine.BasicAtoi("000000"))
}
```

And its output :

```console
$ go run .
12345
12345
0
$
```

### Notions

- [strconv/Atoi](https://golang.org/pkg/strconv/#Atoi)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** ASCII decimal digits, character-to-integer conversion, positional place value, accumulator updates and leading zeros.
- **Prerequisites:** String iteration, digit characters, integer arithmetic and function returns.
- **Expected learning outcomes:** Convert a string containing only digits to an integer without requiring signed-number handling or an error result.
- **Validation and edge cases:** Use the provided cases for ordinary digits, leading zeros and zero; invalid strings are outside this exercise's stated test scope.

## Learning Resources

- [strconv.Atoi API reference](https://pkg.go.dev/strconv#Atoi)
- [Go by Example — Strings and Runes](https://gobyexample.com/strings-and-runes)
- [Go specification — Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
