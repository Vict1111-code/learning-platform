## printnbrbase

### Instructions

Write a function that prints an `int` in a `string` base passed as parameters.

If the base is not valid, the function prints `NV` (Not Valid):

Validity rules for a base :

- A base must contain at least 2 characters.
- Each character of a base must be unique.
- A base should not contain `+` or `-` characters.

The function has to manage negative numbers. (as shown in the example)

### Expected function

```go
func PrintNbrBase(nbr int, base string) {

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
	piscine.PrintNbrBase(125, "0123456789")
	z01.PrintRune('\n')
	piscine.PrintNbrBase(-125, "01")
	z01.PrintRune('\n')
	piscine.PrintNbrBase(125, "0123456789ABCDEF")
	z01.PrintRune('\n')
	piscine.PrintNbrBase(-125, "choumi")
	z01.PrintRune('\n')
	piscine.PrintNbrBase(125, "aa")
	z01.PrintRune('\n')
}
```

And its output :

```console
$ go run .
125
-1111101
7D
-uoi
NV
$
```

### Notions

- [01-edu/z01](https://github.com/01-edu/z01)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Go toolchain, terminal and the original exercise's permitted packages.
- **Skills and concepts:** Positional number systems, base-symbol validation, integer division and remainder, negative values and rune output.
- **Prerequisites:** `printnbr`, `atoi`, integer arithmetic, string iteration and functions.
- **Expected learning outcomes:** Print a signed integer using the supplied digit alphabet; print `NV` for invalid bases.
- **Validation and edge cases:** Test base lengths below 2, duplicate characters, plus/minus symbols, zero, negative values and minimum representable int.

## Learning Resources

- [Go arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [01edu z01 library](https://github.com/01-edu/z01)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
