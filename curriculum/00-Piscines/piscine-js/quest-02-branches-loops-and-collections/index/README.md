## index

### Instructions

Write a function that behaves like the `Index` function.

### Expected function

```go
func Index(s string, toFind string) int {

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
	fmt.Println(piscine.Index("Hello!", "l"))
	fmt.Println(piscine.Index("Salut!", "alu"))
	fmt.Println(piscine.Index("Ola!", "hOl"))
}
```

And its output :

```console
$ go run .
2
1
-1
$
```

### Notions

- [strings/Index](https://golang.org/pkg/strings/#Index)

---

## Skills, Tech Stack & Concepts

- **Source task focus:** Write a function that behaves like the Index function. 
- **Concepts:** functions, arrays, objects, data transformations and algorithms.
- **Tech stack:** JavaScript, task-specified runtime and APIs.
- **Prerequisites:** JS primitives, functions, arrays/objects and relevant core libraries.
- **Expected learning outcomes:** Explain source constraints, implement correct behavior, check boundary and failure cases and justify relevant implementation choices.
- **Estimated difficulty:** Intermediate (provisional).

## Learning Resources

- [MDN JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
- [MDN Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)
- [JavaScript.info](https://javascript.info/)

---

**Navigation:** [↑ Quest 2](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
