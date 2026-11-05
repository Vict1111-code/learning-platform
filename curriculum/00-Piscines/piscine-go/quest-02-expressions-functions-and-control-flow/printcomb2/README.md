## printcomb2

### Instructions

Write a function that prints in ascending order and on a single line: all possible combinations of two different two-digit numbers.

These combinations are separated by a comma and a space.

### Expected function

```go
func PrintComb2() {

}
```

### Usage

Here is a possible program to test your function :

```go
package main

import "piscine"

func main() {
	piscine.PrintComb2()
}
```

This is the incomplete output :

```console
$ go run . | cat -e
00 01, 00 02, 00 03, ..., 00 98, 00 99, 01 02, 01 03, ..., 97 98, 97 99, 98 99$
$
```

### Notions

- [01-edu/z01](https://github.com/01-edu/z01)

---

## Skills, Tech Stack & Concepts

- **Exercise objective:** Write a function that prints in ascending order and on a single line: all possible combinations of two different two-digit numbers. These combinations are separated by a comma and a space. 
- **Concepts:** functions, iteration, type constraints and exact output requirements.
- **Tech stack:** Go, Go standard library and source-permitted packages, terminal.
- **Prerequisites:** Loops, functions, strings, bytes and runes as required by the exercise.
- **Expected learning outcomes:** Explain the difference between byte length and rune count, validate Unicode edge cases when relevant, preserve the original function contract and test independently.
- **Estimated difficulty:** Beginner–Intermediate; editorial classification.

## Learning Resources

- [Go strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example: strings and runes](https://gobyexample.com/strings-and-runes)
- [Go specification](https://go.dev/ref/spec)
