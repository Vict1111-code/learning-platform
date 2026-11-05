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

- **Exercise objective:** Create a new directory called point . - The code below must be copied into a file called main.go inside the point directory. - The necessary changes must be applied so that the program works. - The function setPoint() must work with int . 
- **Concepts:** functions, iteration, type constraints and exact output requirements.
- **Tech stack:** Go, Go standard library and source-permitted packages, terminal.
- **Prerequisites:** Loops, functions, strings, bytes and runes as required by the exercise.
- **Expected learning outcomes:** Explain the difference between byte length and rune count, validate Unicode edge cases when relevant, preserve the original function contract and test independently.
- **Estimated difficulty:** Beginner–Intermediate; editorial classification.

## Learning Resources

- [Go strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go by Example: strings and runes](https://gobyexample.com/strings-and-runes)
- [Go specification](https://go.dev/ref/spec)
