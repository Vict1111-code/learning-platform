## point

### Instructions

Create a new directory called `point`.

- The code below must be copied into a file called `main.go` inside the `point` directory.

- The necessary changes must be applied so that the program works.

- The function `setPoint()` must work with `int`.

### Code to be copied

```go
func setPoint(ptr *point) {
	ptr.x = 42
	ptr.y = 21
}

func main() {
	points := &point{}

	setPoint(points)

	fmt.Printf("x = %d, y = %d\n",points.x, points.y)
}
```

### Usage

```console
$ go run .
x = 42, y = 21
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (provisional editorial classification).
- **Tech stack:** Go, Go compiler, terminal; standard library where allowed by the exercise.
- **Skills and concepts:** Struct declarations, pointer-to-struct parameters, field updates, imports and compiling a `main` package.
- **Prerequisites:** Go variables, functions, integers, struct fields and taking an address.
- **Expected learning:** Complete the provided `setPoint` program so it compiles and prints x = 42, y = 21.
- **Validation:** Preserve the provided program's behavior and verify that the completed program compiles and prints the specified coordinates.

## Learning Resources

- [Structs](https://go.dev/tour/moretypes/2)
- [Pointers to structs](https://go.dev/tour/moretypes/4)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
