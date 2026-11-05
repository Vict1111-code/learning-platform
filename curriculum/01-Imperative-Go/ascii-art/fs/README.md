## ascii-art-fs

### Objectives

You must follow the same [instructions](../README.md) as in the first subject but the second argument must be the name of the template. I know some templates may be hard to read, just do not obsess about it.

### Instructions

- Your project must be written in **Go**.
- The code must respect the [**good practices**](../../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).
- You can see all about the **banners** [here](../).
- The usage must respect this format `go run . [STRING] [BANNER]`, any other formats must return the following usage message:

```console
Usage: go run . [STRING] [BANNER]

EX: go run . something standard
```

If there are other `ascii-art` optional projects implemented, the program should accept other correctly formatted `[OPTION]` and/or `[BANNER]`.  
Additionally, the program must still be able to run with a single `[STRING]` argument.

### Usage

```console
student$ go run . "hello" standard | cat -e
 _              _   _          $
| |            | | | |         $
| |__     ___  | | | |   ___   $
|  _ \   / _ \ | | | |  / _ \  $
| | | | |  __/ | | | | | (_) | $
|_| |_|  \___| |_| |_|  \___/  $
                               $
                               $
student$ go run . "Hello There!" shadow | cat -e
                                                                                         $
_|    _|          _| _|                _|_|_|_|_| _|                                  _| $
_|    _|   _|_|   _| _|   _|_|             _|     _|_|_|     _|_|   _|  _|_|   _|_|   _| $
_|_|_|_| _|_|_|_| _| _| _|    _|           _|     _|    _| _|_|_|_| _|_|     _|_|_|_| _| $
_|    _| _|       _| _| _|    _|           _|     _|    _| _|       _|       _|          $
_|    _|   _|_|_| _| _|   _|_|             _|     _|    _|   _|_|_| _|         _|_|_| _| $
                                                                                         $
                                                                                         $
student$ go run . "Hello There!" thinkertoy | cat -e
                                                $
o  o     o o           o-O-o o                o $
|  |     | |             |   |                | $
O--O o-o | | o-o         |   O--o o-o o-o o-o o $
|  | |-' | | | |         |   |  | |-' |   |-'   $
o  o o-o o o o-o         o   o  o o-o o   o-o O $
                                                $
                                                $
```

### Allowed packages

- Only the [standard Go](https://golang.org/pkg/) packages are allowed

This project will help you learn about :

- The Go file system(**fs**) API
- Data manipulation

---

## Reconstruction learning guide

> Editorial supplement only: the original 01edu instructions above and [audit](./audit/README.md) remain intact, with no replacement of assessment requirements.

### Skills, Tech Stack & Concepts

- **Difficulty:** Beginner–Intermediate (editorial).
- **Tech stack:** Go, source-permitted packages, Git and terminal.
- **Prerequisites:** Base ASCII renderer, banner format and command-line parsing.
- **Concepts:** Select from `standard`, `shadow` and `thinkertoy` banners, validate positional arguments and reuse the base renderer.

### Implementation milestones and validation

Separate banner loading and text rendering; select templates; validate unknown names and usage contract.

**Independent test cases:** Three templates, empty input, newlines, invalid/missing banner and excess arguments. Compare against original examples and audit questions; avoid hardcoded example output.

### Learning Resources

- [Go os.Args](https://pkg.go.dev/os#Args)
- [Go fs package](https://pkg.go.dev/io/fs)
- [Official good practices](../../good-practices/README.md)
