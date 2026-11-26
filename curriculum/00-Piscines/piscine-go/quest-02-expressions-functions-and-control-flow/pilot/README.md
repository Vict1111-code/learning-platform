## pilot

### Instructions

- Create a directory called `pilot`.
- Inside the directory `pilot` create a file `main.go`.
- Copy the code below to `main.go` and add the code needed so that the program compiles.

> Note: You can only add code, not delete.

### Usage

```go
package main

import "fmt"

func main() {
	var donnie Pilot
	donnie.Name = "Donnie"
	donnie.Life = 100.0
	donnie.Age = 24
	donnie.Aircraft = AIRCRAFT1

	fmt.Println(donnie)
}

const AIRCRAFT1 = 1
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go toolchain, compiler, editor.
- **Skills and concepts:** Struct declarations, field names and types, constants, compiler errors, add-only modifications.
- **Prerequisites:** Go basic types, constants, structs and printed formatting.
- **Expected learning outcome:** Make the provided Go program compile by adding necessary type declarations without deleting existing code.
- **Audit status:** No separate `audit/README.md` was found in the current exercise directory; validate against original instructions and supplied examples.

### Implementation considerations

This task follows `point` in the current quest, reinforcing struct declarations and compiler-guided completion. Its placement remains subject to the full prerequisite audit.

## Learning Resources

- [Tour of Go — Structs](https://go.dev/tour/moretypes/2)
- [Go specification — Structs](https://go.dev/ref/spec#Struct_types)

---

**Navigation:** [↑ Quest 2](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
