## appendrange

### Instructions

Write a function that takes an `int` min and an `int` max as parameters. The function should return a slice of `int`s with all the values between the min and max.

Min is included, and max is excluded.

If min is greater than or equal to max, a `nil` slice is returned.

`make` is not allowed for this exercise.

### Expected function

```go
func AppendRange(min, max int) []int {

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
	fmt.Println(piscine.AppendRange(5, 10))
	fmt.Println(piscine.AppendRange(10, 5))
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
- **Skills and concepts:** Slice growth using `append`, half-open intervals and nil slice values.
- **Prerequisites:** `makerange`, loops, slice literals and `append`.
- **Expected learning outcomes:** Build `[min,max)` using append-based construction without `make`; return nil for invalid bounds.
- **Validation and edge cases:** Check equal/reversed bounds and ranges crossing zero; ensure `make` is not used.

## Learning Resources

- [Primary concept documentation](https://go.dev/tour/moretypes/15)
- [Related documentation](https://go.dev/tour/moretypes/11)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
