## concat

### Instructions

Write a function that returns the concatenation of two `string` passed in arguments.

### Expected function

```go
func Concat(str1 string, str2 string) string {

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
	fmt.Println(piscine.Concat("Hello!", " How are you?"))

}
```

And its output :

```console
$ go run .
Hello! How are you?
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial classification).
- **Tech stack:** Go, Go toolchain, terminal; only source-permitted packages.
- **Skills and concepts:** String concatenation, immutable string values, result construction and function return types.
- **Prerequisites:** String literals, functions, return values and the `+` operator.
- **Expected learning outcomes:** Produce a single string composed of the first argument followed immediately by the second; no tokenization is required.
- **Validation and edge cases:** Check both nonempty strings, either argument empty and multibyte text.

## Learning Resources

- [Go string types](https://go.dev/ref/spec#String_types)
- [Go strings and runes](https://go.dev/blog/strings)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
