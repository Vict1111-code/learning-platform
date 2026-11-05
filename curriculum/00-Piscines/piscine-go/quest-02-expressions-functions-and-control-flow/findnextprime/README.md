## findnextprime

### Instructions

Write a function that returns the first prime number that is equal or superior to the `int` passed as parameter.

The function must be optimized in order to avoid time-outs with the tester.

(We consider that only positive numbers can be prime numbers)

### Expected function

```go
func FindNextPrime(nb int) int {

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
	fmt.Println(piscine.FindNextPrime(5))
	fmt.Println(piscine.FindNextPrime(4))
}
```

And its output :

```console
$ go run .
5
5
$
```

---

## Skills, Tech Stack & Concepts

- **Task objective:** Write a function that returns the first prime number that is equal or superior to the int passed as parameter. The function must be optimized in order to avoid time-outs with the tester. (We consider that only positive numbers can
- **Concepts:** iteration, recursion, base cases and algorithm efficiency.
- **Tech stack:** Go, terminal, relevant Go standard packages or source-specified libraries.
- **Prerequisites:** Basic Go declarations, loops and functions; previous quest exercises where applicable.
- **Learning outcome:** Implement the requested function/program, test normal and edge cases, explain type and control-flow decisions, and analyze complexity for algorithms.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Topic documentation](https://go.dev/tour/flowcontrol/12)
- [Go language specification](https://go.dev/ref/spec)
- [Go by Example](https://gobyexample.com/)
