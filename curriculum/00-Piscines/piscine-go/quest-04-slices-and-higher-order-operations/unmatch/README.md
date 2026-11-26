## unmatch

### Instructions

Write a function, `Unmatch`, that returns the element of the slice that does not have a correspondent pair.

- If all the number have a correspondent pair, it should return `-1`.

### Expected function

```go
func Unmatch(a []int) int {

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
	a := []int{1, 2, 3, 1, 2, 3, 4}
	unmatch := piscine.Unmatch(a)
	fmt.Println(unmatch)
}
```

And its output :

```console
$ go run .
4
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; respect source constraints.
- **Skills and concepts:** Occurrence parity, matching pairs, counting occurrences and data invariants.
- **Prerequisites:** Slices, loops, integer comparisons and frequency counts.
- **Expected learning outcomes:** Find the single value lacking a matching pair, returning -1 if all numbers are paired.
- **Validation and edge cases:** Test the example, all-paired values and negative values. Multiple unpaired values are not specified by the original statement.

## Learning Resources

- [Primary documentation](https://go.dev/tour/moretypes/19)
- [Related documentation](https://gobyexample.com/maps)

---

**Navigation:** [↑ Quest 4](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
