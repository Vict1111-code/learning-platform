## capitalize

### Instructions

Write a function that capitalizes the first letter of each word **and** lowercases the rest.

A word is a sequence of **alphanumeric** characters.

### Expected function

```go
func Capitalize(s string) string {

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
	fmt.Println(piscine.Capitalize("Hello! How are you? How+are+things+4you?"))
}
```

And its output :

```console
$ go run .
Hello! How Are You? How+Are+Things+4you?
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, Go toolchain; only source-permitted packages.
- **Skills and concepts:** Word boundary detection using alphanumeric characters, first-letter capitalization and lowercasing remaining letters.
- **Prerequisites:** `toupper`, `tolower`, `isalpha`, character classification and stateful iteration.
- **Expected learning outcomes:** Capitalize the beginning of each alphanumeric word and lowercase its remaining letters, with punctuation acting as a boundary.
- **Validation and edge cases:** Test punctuation-delimited words, digits inside a word, consecutive separators and already-mixed case; follow the source definition of a word.

## Learning Resources

- [strings.ToUpper reference](https://pkg.go.dev/strings#ToUpper)
- [strings.ToLower reference](https://pkg.go.dev/strings#ToLower)

---

**Navigation:** [↑ Quest 3](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
