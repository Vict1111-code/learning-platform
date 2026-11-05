## displayfile

### Instructions

Write a program that displays, on the standard output, the content of a file given as argument.

### Usage :

```console
$ go run .
File name missing
$ echo 'Almost there!!' > quest8.txt
$ go run . quest8.txt main.go
Too many arguments
$ go run . quest8.txt
Almost there!!
```

---

## Skills, Tech Stack & Concepts

- **Task objective:** Write a program that displays, on the standard output, the content of a file given as argument.
- **Concepts:** filesystem traversal, reading/writing streams and CLI argument validation.
- **Tech stack:** Go, terminal CLI, Git and relevant standard packages (subject to task restrictions).
- **Prerequisites:** Earlier exercises in Go syntax, strings, arrays, functions and algorithms.
- **Expected outcomes:** Implement the required program, verify command/output behavior and edge cases, explain algorithm/data-flow decisions and test independently.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Go command-line arguments](https://gobyexample.com/command-line-arguments)
- [Go file reading](https://gobyexample.com/reading-files)
- [Go language specification](https://go.dev/ref/spec)
