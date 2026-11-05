## strlen

### Instructions

- Write a function that counts the `runes` of a `string` and that returns that count.

### Expected function

```go
func StrLen(s string) int {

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
	l := piscine.StrLen("Hello World!")
	fmt.Println(l)
}
```

And its output :

```console
$ go run .
12
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** - Write a function that counts the runes of a string and that returns that count.
- **Core concepts:** Go data types, iteration and control flow; string versus rune behavior where applicable.
- **Tech stack:** Go, terminal, Git.
- **Prerequisites:** Basic tooling and foundational concepts from earlier quests; consult the original instructions for additional constraints.
- **Expected learning:** Explain requirements and concepts, complete the specified work independently, and review the audit's edge cases and quality criteria.

## Learning Resources

- [A Tour of Go](https://go.dev/tour/)
- [Go by Example](https://gobyexample.com/)
