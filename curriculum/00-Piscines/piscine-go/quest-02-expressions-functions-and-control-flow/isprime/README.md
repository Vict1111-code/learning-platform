## isprime

### Instructions

Write a function that returns `true` if the `int` passed as parameter is a prime number. Otherwise it returns `false`.

The function must be optimized in order to avoid time-outs with the tester.

(We consider that only positive numbers can be prime numbers)

(We also consider that 1 is **not** a prime number)

### Expected function

```go
func IsPrime(nb int) bool {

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
	fmt.Println(piscine.IsPrime(5))
	fmt.Println(piscine.IsPrime(4))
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

- **Task objective:** Write a function that returns true if the int passed as parameter is a prime number. Otherwise it returns false . The function must be optimized in order to avoid time-outs with the tester. (We consider that only positive numbers 
- **Concepts:** iteration, recursion, base cases and algorithm efficiency.
- **Tech stack:** Go, terminal, relevant Go standard packages or source-specified libraries.
- **Prerequisites:** Basic Go declarations, loops and functions; previous quest exercises where applicable.
- **Learning outcome:** Implement the requested function/program, test normal and edge cases, explain type and control-flow decisions, and analyze complexity for algorithms.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Topic documentation](https://go.dev/tour/flowcontrol/12)
- [Go language specification](https://go.dev/ref/spec)
- [Go by Example](https://gobyexample.com/)
