## atoi

### Instructions

- Write a function that simulates the behaviour of the `Atoi` function in Go. `Atoi` transforms a number represented as a `string` in a number represented as an `int`.

- `Atoi` returns `0` if the `string` is not considered as a valid number. For this exercise **non-valid `string` chains will be tested**. Some will contain non-digits characters.

- For this exercise the handling of the signs `+` or `-` **does have** to be taken into account.

- This function will **only** have to return the `int`. For this exercise the `error` result of `Atoi` is not required.

### Expected function

```go
func Atoi(s string) int {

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
	fmt.Println(piscine.Atoi("12345"))
	fmt.Println(piscine.Atoi("0000000012345"))
	fmt.Println(piscine.Atoi("012 345"))
	fmt.Println(piscine.Atoi("Hello World!"))
	fmt.Println(piscine.Atoi("+1234"))
	fmt.Println(piscine.Atoi("-1234"))
	fmt.Println(piscine.Atoi("++1234"))
	fmt.Println(piscine.Atoi("--1234"))
}
```

And its output :

```console
$ go run .
12345
12345
0
0
1234
-1234
0
0
$
```

### Notions

- [strconv/Atoi](https://golang.org/pkg/strconv/#Atoi)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** Optional leading signs, decimal parsing, digit validation, rejection of repeated signs and preserving a negative result.
- **Prerequisites:** `basicatoi2`, integer arithmetic, conditionals and validating character sequences.
- **Expected learning outcomes:** Convert a valid signed or unsigned decimal string to an integer, returning 0 for malformed strings, without returning an error value.
- **Validation and edge cases:** Check all supplied positive, negative, repeated-sign, leading-zero and invalid cases; do not silently accept whitespace that the examples reject.

## Learning Resources

- [strconv.Atoi API reference](https://pkg.go.dev/strconv#Atoi)
- [Go specification — Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [Go specification — String types](https://go.dev/ref/spec#String_types)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
