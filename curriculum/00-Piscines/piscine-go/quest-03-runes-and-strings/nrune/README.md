## nrune

### Instructions

Write a function that returns the nth `rune` of a `string`. If not possible, it returns `0`.

### Expected function

```go
func NRune(s string, n int) rune {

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
	z01.PrintRune(piscine.NRune("Hello!", 3))
	z01.PrintRune(piscine.NRune("Salut!", 2))
	z01.PrintRune(piscine.NRune("Bye!", -1))
	z01.PrintRune(piscine.NRune("Bye!", 5))
	z01.PrintRune(piscine.NRune("Ola!", 4))
	z01.PrintRune('\n')
}
```

And its output :

```console
$ go run .
la!
$
```

### Notions

- [rune-literals](https://golang.org/ref/spec#Rune_literals)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Write a function that returns the nth rune of a string . If not possible, it returns 0 .
- **Core concepts:** strings, rune iteration, text manipulation and bounds checking.
- **Tech stack:** Go, source-permitted standard packages, terminal, Git.
- **Prerequisites:** Functions, loops, slices, strings and error/edge-case reasoning as appropriate.
- **Expected outcomes:** Match the exact original contract, handle empty inputs and boundaries, describe algorithmic complexity and validate tests without relying on reference solutions.
- **Difficulty:** Intermediate (provisional).

## Learning Resources

- [Go Tour: slices](https://go.dev/tour/moretypes/7)
- [Go strings and runes](https://go.dev/blog/strings)
- [Go by Example](https://gobyexample.com/)
