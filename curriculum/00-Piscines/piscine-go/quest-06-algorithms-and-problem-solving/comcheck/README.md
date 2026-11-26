## comcheck

### Instructions

Write a program `comcheck` that displays on the standard output `Alert!!!` followed by newline (`'\n'`) if at least one of the arguments passed in parameter matches the `string`:

- `01`, `galaxy` or `galaxy 01`.

- If none of the parameters match, the program displays nothing.

### Usage

```console
$ go run . "I" "Will" "Enter" "the" "galaxy"
Alert!!!
$ go run . "galaxy 01" "do" "you" "hear" "me"
Alert!!!
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial classification).
- **Tech stack:** Go toolchain, terminal and source-permitted packages.
- **Skills and concepts:** Command-line argument iteration, exact string matching, early termination and conditional output.
- **Prerequisites:** `printparams`, string equality, `os.Args` and output routines.
- **Expected learning outcomes:** Print `Alert!!!` with a newline exactly once if any argument is `01`, `galaxy` or `galaxy 01`; otherwise print nothing.
- **Validation and edge cases:** Test the three exact targets, no arguments, partial matches and multiple target arguments. This CLI exercise fits conceptually with Quest 07.

## Learning Resources

- [Go by Example — Command-line arguments](https://gobyexample.com/command-line-arguments)
- [Go os.Args](https://pkg.go.dev/os#Args)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
