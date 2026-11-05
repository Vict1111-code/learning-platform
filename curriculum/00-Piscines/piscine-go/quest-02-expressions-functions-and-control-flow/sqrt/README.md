## sqrt

### Instructions

Write a function that returns the square root of the `int` passed as parameter, if that square root is a whole number. Otherwise it returns `0`.

### Expected function

```go
func Sqrt(nb int) int {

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
	fmt.Println(piscine.Sqrt(4))
	fmt.Println(piscine.Sqrt(3))
}
```

And its output :

```console
$ go run .
2
0
$
```

---

## Skills, Tech Stack & Concepts

- **Exercise objective:** Write a function that returns the square root of the int passed as parameter, if that square root is a whole number. Otherwise it returns 0 . 
- **Concepts:** functions, iteration, type constraints and exact output requirements.
- **Tech stack:** Go, Go standard library and source-permitted packages, terminal.
- **Prerequisites:** Loops, functions, strings, bytes and runes as required by the exercise.
- **Expected learning outcomes:** Explain the difference between byte length and rune count, validate Unicode edge cases when relevant, preserve the original function contract and test independently.
- **Estimated difficulty:** Beginner–Intermediate; editorial classification.

## Learning Resources

- [Go strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example: strings and runes](https://gobyexample.com/strings-and-runes)
- [Go specification](https://go.dev/ref/spec)
