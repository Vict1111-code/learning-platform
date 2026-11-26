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

- **Estimated difficulty:** Beginner–Intermediate (provisional editorial classification).
- **Tech stack:** Go, Go compiler, terminal; standard library where allowed by the exercise.
- **Skills and concepts:** Passing two `*int` arguments, temporary storage and aliasing.
- **Prerequisites:** Pointer dereference and integer assignment.
- **Expected learning:** Exchange the contents of the two pointed-to integers, including when equal values are supplied.
- **Validation:** Test different values, equal values and passing the same address twice.

## Learning Resources

- [Pointers](https://go.dev/tour/moretypes/1)
- [Assignments](https://go.dev/ref/spec#Assignments)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
