## printprogramname

### Instructions

Write a **program** that prints the name of the program.

Example of output :

```console
student/piscine/printprogramname$ go build main.go
student/piscine/printprogramnane$ ./main
main
student/piscine/printprogramname$ go build
student/piscine/printprogramname$ ./printprogramname | cat -e
printprogramname$
student/piscine/printprogramname$ go build -o Nessy
student/piscine/printprogramname$ ./Nessy
Nessy
student/piscine/printprogramname$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial).
- **Tech stack:** Go, Go compiler, terminal and source-permitted output packages.
- **Skills and concepts:** Executable names, argument vector index zero, program builds and path-base extraction.
- **Prerequisites:** `printparams` concepts, Go `os.Args`, shell commands and the `go build` workflow.
- **Expected learning outcomes:** Print the actual executable name, respecting the different binaries created by `go build main.go`, `go build` and `go build -o Nessy`.
- **Validation and edge cases:** Test binaries with different names and paths; avoid hardcoding `main` or a particular project directory.

## Learning Resources

- [os.Args reference](https://pkg.go.dev/os#Args)
- [filepath.Base reference](https://pkg.go.dev/path/filepath#Base)
- [Go command — build](https://pkg.go.dev/cmd/go#hdr-Compile_packages_and_dependencies)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
