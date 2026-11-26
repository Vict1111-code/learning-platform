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

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, standard libraries only where the original task allows.
- **Skills and concepts:** Exactly-one-argument validation, file reading, stdout output and CLI error messaging.
- **Prerequisites:** `printparams`, `os.Args`, file-reading basics and output functions.
- **Expected learning outcomes:** Print the content of a single specified file; emit the exact provided messages for missing filename or too many arguments.
- **Validation and edge cases:** Test no arguments, multiple arguments, a valid file and an inaccessible file; the source provides no explicit failure-message contract for inaccessible files.

## Learning Resources

- [os.ReadFile reference](https://pkg.go.dev/os#ReadFile)
- [Go by Example — Reading Files](https://gobyexample.com/reading-files)

---

**Navigation:** [↑ Quest 7](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
