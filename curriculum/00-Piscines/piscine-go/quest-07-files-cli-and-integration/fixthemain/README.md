## Fix the Main

### Instructions

Fix the following program.

### Program to fix

```go
package piscine

func PrintStr(s string) {
	for _, r := range s {
		z01.PrintRune(r)
	}
}

func CloseDoor(ptrDoor *Door) bool {
	PrintStr("Door Closing...")
	state = CLOSE
	return true
}

func IsDoorOpen(Door Door) {
	PrintStr("is the Door opened ?")
	return Door.state = OPEN
}

func IsDoorClose(ptrDoor *Door) bool {
	PrintStr("is the Door closed ?")
}

func main() {
	door := &Door{}

	OpenDoor(door)
	if IsDoorClose(door) {
		OpenDoor(door)
	}
	if IsDoorOpen(door) {
		CloseDoor(door)
	}
	if door.state == OPEN {
		CloseDoor(door)
	}
}
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate–Advanced (editorial, not official).
- **Tech stack:** Go, terminal, standard libraries only where the original task allows.
- **Skills and concepts:** Compilation debugging, struct and enum-like constants, pointer versus value receivers/parameters, return types and missing names.
- **Prerequisites:** `point`, `pilot`, structs, pointers, functions, boolean expressions and Go compiler diagnostics.
- **Expected learning outcomes:** Repair the supplied door-state program so that declarations, function signatures, state updates and main-package structure are internally consistent.
- **Validation and edge cases:** Check compilation and expected door transitions; the supplied program does not include a complete output contract, so distinguish diagnostic expectations from original instructions.

## Learning Resources

- [Go by Example — Structs](https://gobyexample.com/structs)
- [Go specification — Function declarations](https://go.dev/ref/spec#Function_declarations)
- [Go Tour — Pointers to structs](https://go.dev/tour/moretypes/4)

---

**Navigation:** [↑ Quest 7](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
