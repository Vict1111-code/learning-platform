## printstr

### Instructions

- Write a function that prints one by one the characters of a `string` on the screen.

### Expected function

```go
func PrintStr(s string) {

}
```

### Hints

Here is a possible program to test your function :

```go
package main

import "piscine"

func main() {
	piscine.PrintStr("Hello World!")
}
```

And its output :

```console
go run . | cat -e
Hello World!
```

### Notions

- [01-edu/z01](https://github.com/01-edu/z01)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial).
- **Tech stack:** Go, Go compiler, terminal and source-permitted output packages.
- **Skills and concepts:** Iterating Unicode code points using `range`, function signatures and rune output.
- **Prerequisites:** `printalphabet`, Go functions, strings and iteration.
- **Expected learning outcomes:** Implement `PrintStr(s string)` to print the supplied string character by character without returning a value.
- **Validation and edge cases:** Check ASCII text, an empty string and Unicode input; the expected function itself is not asked to append a newline.

## Learning Resources

- [Go strings, bytes and runes](https://go.dev/blog/strings)
- [01edu z01](https://github.com/01-edu/z01)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
