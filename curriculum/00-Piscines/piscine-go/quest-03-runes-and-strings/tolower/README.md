## tolower

### Instructions

Write a function that lower cases for each letter in a `string`.

### Expected function

```go
func ToLower(s string) string {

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
	fmt.Println(piscine.ToLower("Hello! How are you?"))
}
```

And its output :

```console
$ go run .
hello! how are you?
$
```

### Notions

- [strings/ToLower](https://golang.org/pkg/strings/#ToLower)

---

## Skills, Tech Stack & Concepts

- **Exercise goal:** Write a function that lower cases for each letter in a string .
- **Skills and concepts:** algorithms, control flow and input constraints.
- **Tech stack:** Go, pointers and typed collections, terminal and source-allowed packages.
- **Prerequisites:** Control flow, slices, structs, pointers and function signatures, depending on the original task.
- **Expected learning:** Meet the original function contract, reason about mutability and invariants, test empty/singleton and boundary cases, and explain time/space costs.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go pointers](https://go.dev/tour/moretypes/1)
- [Go slices](https://go.dev/tour/moretypes/7)
- [Effective Go](https://go.dev/doc/effective_go)
