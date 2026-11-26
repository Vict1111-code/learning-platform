## ultimatedivmod

### Instructions

Create the following function.

### Expected function

```go
func UltimateDivMod(a *int, b *int) {

}
```
`UltimateDivMod` should divide the dereferenced value of `a` by the dereferenced value of `b`.
- Store the result of the division in the `int` which `a` points to.
- Store the remainder of the division in the `int` which `b` points to.

### Usage

Here is a possible program to test your function :

```go
package main

import (
	"fmt"
	"piscine"
)

func main() {
	a := 13
	b := 2
	piscine.UltimateDivMod(&a, &b)
	fmt.Println(a)
	fmt.Println(b)
}
```

And its output :

```console
$ go run .
6
1
$
```

### Notions

- [Pointers](https://golang.org/ref/spec#Pointer_types)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (provisional editorial classification).
- **Tech stack:** Go, Go compiler, terminal; standard library where allowed by the exercise.
- **Skills and concepts:** In-place quotient/remainder updates, pointer aliasing, preserving original operands.
- **Prerequisites:** Complete `DivMod` first and understand pointer mutation.
- **Expected learning:** Store quotient in `*a` and remainder in `*b`, preserving both original values for the calculation.
- **Validation:** Respect the original function signature, test the provided example and check boundary cases. Do not assume unspecified division-by-zero behavior is defined by the source.

## Learning Resources

- [Assignments](https://go.dev/ref/spec#Assignments)
- [Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
