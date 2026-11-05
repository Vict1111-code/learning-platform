## enigma

### Instructions

Write a function called `Enigma` that receives pointers as arguments and move its values around to hide them.

This function will put :

- `a` into `c`.
- `c` into `d`.
- `d` into `b`.
- `b` into `a`.

### Expected function

```go
func Enigma(a ***int, b *int, c *******int, d ****int) {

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
	x := 5
	y := &x
	z := &y
	a := &z

	w := 2
	b := &w

	u := 7
	e := &u
	f := &e
	g := &f
	h := &g
	i := &h
	j := &i
	c := &j

	k := 6
	l := &k
	m := &l
	n := &m
	d := &n

	fmt.Println(***a)
	fmt.Println(*b)
	fmt.Println(*******c)
	fmt.Println(****d)

	piscine.Enigma(a, b, c, d)

	fmt.Println("After using Enigma")
	fmt.Println(***a)
	fmt.Println(*b)
	fmt.Println(*******c)
	fmt.Println(****d)

}
```

And its output :

```console
$ go run .
5
2
7
6
After using Enigma
2
6
5
7
$
```

---

## Skills, Tech Stack & Concepts

- **Task objective:** Write a function called Enigma that receives pointers as arguments and move its values around to hide them. This function will put : - a into c . - c into d . - d into b . - b into a .
- **Concepts:** integration of earlier language and algorithmic skills.
- **Tech stack:** Go, terminal CLI, Git and relevant standard packages (subject to task restrictions).
- **Prerequisites:** Earlier exercises in Go syntax, strings, arrays, functions and algorithms.
- **Expected outcomes:** Implement the required program, verify command/output behavior and edge cases, explain algorithm/data-flow decisions and test independently.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go command-line arguments](https://gobyexample.com/command-line-arguments)
- [Go file reading](https://gobyexample.com/reading-files)
- [Go language specification](https://go.dev/ref/spec)
