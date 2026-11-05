## swap

### Instructions

- Write a function that takes two **pointers to an `int`** (`*int`) and swaps their contents.

### Expected function

```go
func Swap(a *int, b *int) {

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
	a := 0
	b := 1
	piscine.Swap(&a, &b)
	fmt.Println(a)
	fmt.Println(b)
}
```

And its output :

```console
$ go run .
1
0
$
```

### Notions

- [Pointers](https://golang.org/ref/spec#Pointer_types)

---

## Skills, Tech Stack & Concepts

- **Exercise objective:** - Write a function that takes two pointers to an int ( int ) and swaps their contents. 
- **Concepts:** functions, iteration, type constraints and exact output requirements.
- **Tech stack:** Go, Go standard library and source-permitted packages, terminal.
- **Prerequisites:** Loops, functions, strings, bytes and runes as required by the exercise.
- **Expected learning outcomes:** Explain the difference between byte length and rune count, validate Unicode edge cases when relevant, preserve the original function contract and test independently.
- **Estimated difficulty:** Beginner–Intermediate; editorial classification.

## Learning Resources

- [Go strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example: strings and runes](https://gobyexample.com/strings-and-runes)
- [Go specification](https://go.dev/ref/spec)
