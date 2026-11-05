## convertbase

### Instructions

Write a function that receives three arguments:

- `nbr`: A string representing a numberic value in a [base](https://simple.wikipedia.org/wiki/Base_(mathematics)).

- `baseFrom`: A string representing the base `nbr` it's using.

- `baseTo`: A string representing the base `nbr` should be represented in the returned value.

Only valid bases will be tested.

Negative numbers will not be tested.

### Expected function

```go
func ConvertBase(nbr, baseFrom, baseTo string) string {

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
	result := piscine.ConvertBase("101011", "01", "0123456789")
	fmt.Println(result)
}
```

And its output :

```console
$ go run .
43
$
```

---

## Skills, Tech Stack & Concepts

- **Task objective:** Write a function that receives three arguments: - nbr : A string representing a numberic value in a [base](https://simple.wikipedia.org/wiki/Base_(mathematics)). - baseFrom : A string representing the base nbr it's using. - baseTo : A 
- **Concepts:** integer representation and base conversion.
- **Tech stack:** Go, terminal CLI, Git and relevant standard packages (subject to task restrictions).
- **Prerequisites:** Earlier exercises in Go syntax, strings, arrays, functions and algorithms.
- **Expected outcomes:** Implement the required program, verify command/output behavior and edge cases, explain algorithm/data-flow decisions and test independently.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go command-line arguments](https://gobyexample.com/command-line-arguments)
- [Go file reading](https://gobyexample.com/reading-files)
- [Go language specification](https://go.dev/ref/spec)
