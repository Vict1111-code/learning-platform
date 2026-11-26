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

- **Estimated difficulty:** Intermediate–Advanced (editorial classification).
- **Tech stack:** Go toolchain, terminal and source-permitted packages.
- **Skills and concepts:** Multiple pointer indirection, value rotation, aliasing and temporary storage.
- **Prerequisites:** `pointone`, `ultimatepointone`, `swap`, dereference operators and type matching.
- **Expected learning outcomes:** Rotate the four underlying integer values across pointer arguments with different indirection depths exactly as specified.
- **Validation and edge cases:** Check the supplied initial and final values; understand that the stated mapping `a→c→d→b→a` refers to underlying values, not pointer addresses.

## Learning Resources

- [A Tour of Go — Pointers](https://go.dev/tour/moretypes/1)
- [Go pointer types](https://go.dev/ref/spec#Pointer_types)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
