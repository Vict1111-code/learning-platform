## sortparams

### Instructions

Write a **program** that prints the arguments received in the command line in ASCII order.

Example of output :

```console
$ go run . 1 a 2 A 3 b 4 C
1
2
3
4
A
C
a
b
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Go, terminal, standard libraries only where the original task allows.
- **Skills and concepts:** ASCII/byte-order lexicographic sorting, string comparison, sorting command-line argument slices.
- **Prerequisites:** `printparams`, `revparams`, `sortintegertable` and `compare`.
- **Expected learning outcomes:** Print each command-line argument on its own line in ASCII sorting order.
- **Validation and edge cases:** Test mixed uppercase and lowercase letters, digits, duplicate arguments and no arguments.

## Learning Resources

- [Go strings.Compare](https://pkg.go.dev/strings#Compare)
- [Go slices.Sort](https://pkg.go.dev/slices#Sort)

---

**Navigation:** [↑ Quest 7](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
