## ultimatepointone

### Instructions

- Write a function that takes a **pointer to a pointer to a pointer to an `int`** as argument and gives to this `int` the value of 1.

### Expected function

```go
func UltimatePointOne(n ***int) {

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
	b := &a
	n := &b
	piscine.UltimatePointOne(&n)
	fmt.Println(a)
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

- **Estimated difficulty:** Intermediate (provisional editorial classification).
- **Tech stack:** Go, Go compiler, terminal; standard library where allowed by the exercise.
- **Skills and concepts:** Nested pointer levels (`***int`), dereferencing and mutating underlying values.
- **Prerequisites:** Understanding `*int` and the `PointOne` exercise.
- **Expected learning:** Navigate three pointer levels and update the original integer without changing the function signature.
- **Validation:** Test that mutation reaches the original integer through all three pointer levels.

## Learning Resources

- [Pointer types](https://go.dev/ref/spec#Pointer_types)
- [Pointers](https://go.dev/tour/moretypes/1)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
