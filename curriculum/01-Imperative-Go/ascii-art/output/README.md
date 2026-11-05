## ascii-art-output

### Objectives

- You must follow the same [instructions](../README.md) as in the first subject **while** writing the result into a file.

The file must be named by using the flag `--output=<fileName.txt>`, in which `--output` is the flag and `<fileName.txt>` is the file name which will contain the output.

- The flag must have exactly the same format as above, any other formats must return the following usage message:

```console
Usage: go run . [OPTION] [STRING] [BANNER]

EX: go run . --output=<fileName.txt> something standard
```

If there are other `ascii-art` optional projects implemented, the program should accept other correctly formatted `[OPTION]` and/or `[BANNER]`.
Additionally, the program must still be able to run with a single `[STRING]` argument.

### Instructions

- Your project must be written in **Go**.
- The code must respect the [**good practices**](../../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Usage

```console
student$ go run . --output=banner.txt "hello" standard
student$ cat -e banner.txt
 _              _   _          $
| |            | | | |         $
| |__     ___  | | | |   ___   $
|  _ \   / _ \ | | | |  / _ \  $
| | | | |  __/ | | | | | (_) | $
|_| |_|  \___| |_| |_|  \___/  $
                               $
                               $
student$ go run . --output=banner.txt 'Hello There!' shadow
student$ cat -e banner.txt
                                                                                         $
_|    _|          _| _|                _|_|_|_|_| _|                                  _| $
_|    _|   _|_|   _| _|   _|_|             _|     _|_|_|     _|_|   _|  _|_|   _|_|   _| $
_|_|_|_| _|_|_|_| _| _| _|    _|           _|     _|    _| _|_|_|_| _|_|     _|_|_|_| _| $
_|    _| _|       _| _| _|    _|           _|     _|    _| _|       _|       _|          $
_|    _|   _|_|_| _| _|   _|_|             _|     _|    _|   _|_|_| _|         _|_|_| _| $
                                                                                         $
                                                                                         $
student$
```

### Allowed packages

- Only the [standard Go](https://pkg.go.dev/std) packages are allowed

This project will help you learn about :

- The Go file system(**fs**) API
- Data manipulation

---

## Reconstruction learning guide

> Editorial supplement only: the original 01edu instructions above and [audit](./audit/README.md) remain intact, with no replacement of assessment requirements.

### Skills, Tech Stack & Concepts

- **Difficulty:** Intermediate (editorial).
- **Tech stack:** Go, source-permitted packages, Git and terminal.
- **Prerequisites:** Base ASCII renderer, file I/O and positional argument handling.
- **Concepts:** Write rendered ASCII output to a named file using the source-specified `--output=` flag without breaking ordinary CLI behavior.

### Implementation milestones and validation

Generate output independently of destination; validate flag; write bytes and verify file content.

**Independent test cases:** Valid path, unknown flag, missing filename, permissions and multiline/banners. Compare against original examples and audit questions; avoid hardcoded example output.

### Learning Resources

- [Go os.WriteFile](https://pkg.go.dev/os#WriteFile)
- [Go io package](https://pkg.go.dev/io)
- [Official good practices](../../good-practices/README.md)
