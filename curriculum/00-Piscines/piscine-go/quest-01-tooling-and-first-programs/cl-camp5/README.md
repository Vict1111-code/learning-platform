## cl-camp5

### Instructions

"keep looking..."

Create a file `lookagain.sh`, which will look, from the current directory and its sub-folders for:

- all the files ending with `.sh`.

That command will only show the name of the files without the `.sh`.
The files will be in descending order (as shown in the below example).

### Usage

```console
$ ./lookagain.sh | cat -e
file3$
file2$
file1$
$
```

### Hint

A little `cut`ing might be useful...

---

## Skills, Tech Stack & Concepts

- **Task focus:** "keep looking..." Create a file lookagain.sh , which will look, from the current directory and its sub-folders for: - all the files ending with .sh . That command will only show the name of the files without the .sh . The files will be in d
- **Concepts:** shell commands, files, terminal workflows and Git.
- **Tech stack:** Go, terminal, Git and any task-specific allowed libraries.
- **Prerequisites:** Foundational Go syntax, functions, variables and the relevant concepts introduced in earlier quest exercises.
- **Expected learning:** Explain the requested behavior and edge cases, implement the original interface and test the result independently; discuss approach and complexity when applicable.
- **Difficulty:** Beginner (estimated).

## Learning Resources

- [Relevant topic guide](https://git-scm.com/book/en/v2)
- [A Tour of Go](https://go.dev/tour/)
- [Go by Example](https://gobyexample.com/)

The original requirements and references remain intact.
