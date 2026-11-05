## isprintable

### Instructions

Write a function that returns `true` if the `string` passed as a parameter contains only printable characters, otherwise, returns `false`.

### Expected function

```go
func IsPrintable(s string) bool {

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
	fmt.Println(piscine.IsPrintable("Hello"))
	fmt.Println(piscine.IsPrintable("Hello\n"))

}
```

And its output :

```console
$ go run .
true
false
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** Write a function that returns true if the string passed as a parameter contains only printable characters, otherwise, returns false .
- **Core concepts:** basic algorithms, pure functions and parameter validation.
- **Tech stack:** Go, source-permitted standard packages, terminal, Git.
- **Prerequisites:** Functions, loops, slices, strings and error/edge-case reasoning as appropriate.
- **Expected outcomes:** Match the exact original contract, handle empty inputs and boundaries, describe algorithmic complexity and validate tests without relying on reference solutions.
- **Difficulty:** Intermediate (provisional).

## Learning Resources

- [Go Tour: slices](https://go.dev/tour/moretypes/7)
- [Go strings and runes](https://go.dev/blog/strings)
- [Go by Example](https://gobyexample.com/)
