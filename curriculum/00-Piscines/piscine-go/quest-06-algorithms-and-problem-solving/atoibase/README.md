## atoibase

### Instructions

Write a function that takes two arguments:

- `s`: a numeric `string` in a given [base](https://simple.wikipedia.org/wiki/Base_(mathematics)).
- `base`: a `string` representing all the different digits that can represent a numeric value.

And return the integer value of `s` in the given `base`.

If the base is not valid it returns `0`.

Validity rules for a base :

- A base must contain at least 2 characters.
- Each character of a base must be unique.
- A base should not contain `+` or `-` characters.

String number must contain only elements that are in base.

Only valid `string` numbers will be tested.

The function **does not have** to manage negative numbers.

### Expected function

```go
func AtoiBase(s string, base string) int {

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
	fmt.Println(piscine.AtoiBase("125", "0123456789"))
	fmt.Println(piscine.AtoiBase("1111101", "01"))
	fmt.Println(piscine.AtoiBase("7D", "0123456789ABCDEF"))
	fmt.Println(piscine.AtoiBase("uoi", "choumi"))
	fmt.Println(piscine.AtoiBase("bbbbbab", "-ab"))
}
```

And its output :

```console
$ go run .
125
125
125
125
0
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Go toolchain, terminal and the original exercise's permitted packages.
- **Skills and concepts:** Place-value accumulation, digit lookup, custom radix and invalid base detection.
- **Prerequisites:** `printnbrbase`, `basicatoi2`, string traversal and integer multiplication.
- **Expected learning outcomes:** Interpret a valid unsigned digit string using the supplied valid digit alphabet, returning 0 for invalid bases.
- **Validation and edge cases:** Test binary, decimal, hexadecimal and custom bases; negative strings and malformed number strings are outside the stated test scope.

## Learning Resources

- [Go string types](https://go.dev/ref/spec#String_types)
- [Go arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
