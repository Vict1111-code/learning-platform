## rot14

### Instructions

Write a function `rot14` that returns the `string` within the parameter transformed into a `rot14 string`.
Each letter will be replaced by the letter 14 spots ahead in the alphabetical order.

- 'z' becomes 'n' and 'Z' becomes 'N'. The case of the letter stays the same.

### Expected function

```go
func Rot14(s string) string {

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
	result := piscine.Rot14("Hello! How are You?")

	for _, r := range result {
		z01.PrintRune(r)
	}
	z01.PrintRune('\n')
}
```

And its output :

```console
$ go run .
Vszzc! Vck ofs Mci?
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** Write a function rot14 that returns the string within the parameter transformed into a rot14 string . Each letter will be replaced by the letter 14 spots ahead in the alphabetical order. - 'z' becomes 'n' and 'Z' becomes 'N'. The case 
- **Core concepts:** basic algorithms, pure functions and parameter validation.
- **Tech stack:** Go, source-permitted standard packages, terminal, Git.
- **Prerequisites:** Functions, loops, slices, strings and error/edge-case reasoning as appropriate.
- **Expected outcomes:** Match the exact original contract, handle empty inputs and boundaries, describe algorithmic complexity and validate tests without relying on reference solutions.
- **Difficulty:** Intermediate (provisional).

## Learning Resources

- [Go Tour: slices](https://go.dev/tour/moretypes/7)
- [Go strings and runes](https://go.dev/blog/strings)
- [Go by Example](https://gobyexample.com/)
