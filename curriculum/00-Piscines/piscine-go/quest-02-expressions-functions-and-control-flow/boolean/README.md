## boolean

### Instructions

Create a new directory called `boolean`.

- The code below must be copied into a file called `main.go` inside of the `boolean` directory.

- The necessary changes must be applied for the program to work.

### Code to be copied

```go
func printStr(s string) {
	for _, r := range s {
		z01.PrintRune(r)
	}
	z01.PrintRune('\n')
}

func isEven(nbr int) boolean {
	if even(nbr) == 1 {
		return yes
	} else {
		return no
	}
}

func main() {
	if isEven(lengthOfArg) == 1 {
		printStr(EvenMsg)
	} else {
		printStr(OddMsg)
	}
}
```

### Usage

```console
$ go run . "not" "odd"
I have an even number of arguments
$ go run . "not even"
I have an odd number of arguments
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Go, Go toolchain and terminal; use only imports and packages permitted by the original statement.
- **Skills and concepts:** Custom type declarations and constants, boolean-style return values, integer parity, command-line argument counting, package imports and conditional branching.
- **Prerequisites:** Go functions, integer operators, constants, `if` statements, `os.Args` and basic program structure.
- **Expected learning outcomes:** Restore the incomplete source without changing its intended behavior; distinguish counting command-line arguments from counting words inside one argument, and reproduce the two specified messages.
- **Validation and edge cases:** Run both supplied invocations and test zero and multiple command-line arguments.

## Learning Resources

- [Command-line arguments (Go by Example)](https://gobyexample.com/command-line-arguments)
- [Go specification — Type definitions](https://go.dev/ref/spec#Type_definitions)
- [Go specification — Constants](https://go.dev/ref/spec#Constants)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
