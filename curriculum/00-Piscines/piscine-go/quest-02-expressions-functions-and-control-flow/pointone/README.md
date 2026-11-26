## pointone

### Instructions

- Write a function that takes a **pointer to an `int`** as argument and gives to this `int` the value of 1.

### Expected function

```go
func PointOne(n *int) {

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
	n := 0
	piscine.PointOne(&n)
	fmt.Println(n)
}
```

And its output :

```console
$ go run .
1
$
```

### Notions

- [Pointers](https://golang.org/ref/spec#Pointer_types)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (provisional editorial classification).
- **Tech stack:** Go, Go compiler, terminal; standard library where allowed by the exercise.
- **Skills and concepts:** Pointers to `int`, address-of and dereference operators, in-place mutation.
- **Prerequisites:** Go function signatures, basic integers and variables.
- **Expected learning:** Implement `PointOne(*int)` to update the caller's integer to 1.
- **Validation:** Test that the caller's original integer changes to 1, not merely a local copy.

## Learning Resources

- [Pointers](https://go.dev/tour/moretypes/1)
- [Pointer types](https://go.dev/ref/spec#Pointer_types)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
