## join

### Instructions

Write a function that returns the concatenation of all the `string`s of a slice of `string`s **separated** by the separator passed as the argument `sep`.

### Expected function

```go
func Join(strs []string, sep string) string {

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
	toConcat := []string{"Hello!", " How", " are", " you?"}
	fmt.Println(piscine.Join(toConcat, ":"))
}
```

And its output :

```console
$ go run .
Hello!: How: are: you?
$
```

### Notions

- [strings/Join](https://golang.org/pkg/strings/#Join)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Write a function that returns the concatenation of all the string s of a slice of string s separated by the separator passed as the argument sep .
- **Core concepts:** tokenization, substrings, string construction and Unicode-safe operations.
- **Tech stack:** Go, source-permitted standard packages, terminal, Git.
- **Prerequisites:** Functions, loops, slices, strings and error/edge-case reasoning as appropriate.
- **Expected outcomes:** Match the exact original contract, handle empty inputs and boundaries, describe algorithmic complexity and validate tests without relying on reference solutions.
- **Difficulty:** Intermediate (provisional).

## Learning Resources

- [Go Tour: slices](https://go.dev/tour/moretypes/7)
- [Go strings and runes](https://go.dev/blog/strings)
- [Go by Example](https://gobyexample.com/)
