## islower

### Instructions

Write a function that returns `true` if the `string` passed as the parameter contains only lowercase characters, otherwise, returns `false`.

### Expected function

```go
func IsLower(s string) bool {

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
	fmt.Println(piscine.IsLower("hello"))
	fmt.Println(piscine.IsLower("hello!"))

}
```

And its output :

```console
$ go run .
true
false
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only source-permitted packages.
- **Skills and concepts:** Character-category predicates, lowercase classification and rejecting symbols outside the specified category.
- **Prerequisites:** `isalpha`, iteration, conditionals and character comparisons.
- **Expected learning outcomes:** Return true only when the given string contains lowercase characters exclusively, following the supplied examples.
- **Validation and edge cases:** Test lowercase letters, mixed case, punctuation, digits and multibyte letters. The source does not specify the empty-string case or Unicode classification scope.

## Learning Resources

- [unicode.IsLower reference](https://pkg.go.dev/unicode#IsLower)
- [Go rune literals](https://go.dev/ref/spec#Rune_literals)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
