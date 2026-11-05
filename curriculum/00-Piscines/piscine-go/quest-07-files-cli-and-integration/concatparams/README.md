## concatparams

### Instructions

Write a function that takes the arguments received in parameters and returns them as a `string`.
The `string` is the result of all the arguments concatenated with a newline (`\n`) between.

### Expected function

```go
func ConcatParams(args []string) string {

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
	test := []string{"Hello", "how", "are", "you?"}
	fmt.Println(piscine.ConcatParams(test))
}
```

And its output :

```console
$ go run .
Hello
how
are
you?
$
```

---

## Skills, Tech Stack & Concepts

- **Task objective:** Write a function that takes the arguments received in parameters and returns them as a string . The string is the result of all the arguments concatenated with a newline ( \n ) between.
- **Concepts:** filesystem traversal, reading/writing streams and CLI argument validation.
- **Tech stack:** Go, terminal CLI, Git and relevant standard packages (subject to task restrictions).
- **Prerequisites:** Earlier exercises in Go syntax, strings, arrays, functions and algorithms.
- **Expected outcomes:** Implement the required program, verify command/output behavior and edge cases, explain algorithm/data-flow decisions and test independently.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go command-line arguments](https://gobyexample.com/command-line-arguments)
- [Go file reading](https://gobyexample.com/reading-files)
- [Go language specification](https://go.dev/ref/spec)
