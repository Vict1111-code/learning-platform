## makerange

### Instructions

Write a function that takes an `int` min and an `int` max as parameters.
The function must return a slice of `int`s with all the values between min and max.

Min is included, and max is excluded.

If min is greater than or equal to max, a `nil` slice is returned.

`append` is not allowed for this exercise.

### Expected function

```go
func MakeRange(min, max int) []int {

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
	fmt.Println(piscine.MakeRange(5, 10))
	fmt.Println(piscine.MakeRange(10, 5))
}
```

And its output :

```console
$ go run .
[5 6 7 8 9]
[]
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; respect original source constraints.
- **Skills and concepts:** Slice allocation with `make`, half-open integer intervals, direct indexing and nil slices.
- **Prerequisites:** Integer loops, slice length, `make` and indexing.
- **Expected learning outcomes:** Build `[min,max)` and return nil when min >= max, without using `append`.
- **Validation and edge cases:** Check equal/reversed bounds, zero and negative values; verify the forbidden `append` is absent.

## Learning Resources

- [Primary concept documentation](https://go.dev/tour/moretypes/13)
- [Related documentation](https://go.dev/tour/moretypes/10)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
