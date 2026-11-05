## divmod

### Instructions

- Write a function that will be formatted as below.

### Expected function

```go
func DivMod(a int, b int, div *int, mod *int) {

}
```

- This function will divide the `int` **a** and **b**.
- The result of this division will be stored in the `int` pointed by **div**.
- The remainder of this division will be stored in the `int` pointed by **mod**.

### Usage

Here is a possible program to test your function :

```go
package main

import (
	"fmt"
	"piscine"
)

func main() {
	a := 13
	b := 2
	var div int
	var mod int
	piscine.DivMod(a, b, &div, &mod)
	fmt.Println(div)
	fmt.Println(mod)
}
```

And its output :

```console
$ go run .
6
1
$
```

### Notions

- [Pointers](https://golang.org/ref/spec#Pointer_types)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (provisional editorial classification).
- **Tech stack:** Go, Go compiler, terminal; standard library where allowed by the exercise.
- **Skills and concepts:** Integer division and remainder; pointer output parameters and side effects.
- **Prerequisites:** Division `/`, remainder `%`, pointers and function parameters.
- **Expected learning:** Write quotient and remainder into the two output pointers; consider the divisor-zero constraint when testing.
- **Validation:** Respect the original function signature, test the provided example and check boundary cases. Do not assume unspecified division-by-zero behavior is defined by the source.

## Learning Resources

- [Arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [Pointers](https://go.dev/tour/moretypes/1)
