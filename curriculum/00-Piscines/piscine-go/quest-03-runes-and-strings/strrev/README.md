## strrev

### Instructions

- Write a function that reverses a `string`.

- This function will **return** the reversed `string`.

### Expected function

```go
func StrRev(s string) string {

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
	s := "Hello World!"
	s = piscine.StrRev(s)
	fmt.Println(s)
}
```

And its output :

```console
$ go run .
!dlroW olleH
$
```

---

## Skills, Tech Stack & Concepts

- **Exercise goal:** - Write a function that reverses a string . - This function will return the reversed string .
- **Skills and concepts:** algorithms, control flow and input constraints.
- **Tech stack:** Go, pointers and typed collections, terminal and source-allowed packages.
- **Prerequisites:** Control flow, slices, structs, pointers and function signatures, depending on the original task.
- **Expected learning:** Meet the original function contract, reason about mutability and invariants, test empty/singleton and boundary cases, and explain time/space costs.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go slices](https://go.dev/tour/moretypes/7)
- [Effective Go](https://go.dev/doc/effective_go)
