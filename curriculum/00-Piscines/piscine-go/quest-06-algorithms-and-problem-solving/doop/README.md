## doop

### Instructions

Write a program that is called `doop`.

The program has to be used with three arguments:

- A value
- An operator, one of : `+`, `-`, `/`, `*`, `%`
- Another value

In case of an invalid operator, value, number of arguments or an overflow, the programs prints nothing.

The program has to handle the modulo and division operations by 0 as shown on the output examples below.

### Usage

```console
$ go run .
$ go run . 1 + 1 | cat -e
2
$
$ go run . hello + 1
$ go run . 1 p 1
$ go run . 1 / 0 | cat -e
No division by 0
$
$ go run . 1 % 0 | cat -e
No modulo by 0
$
$ go run . 9223372036854775807 + 1
$ go run . -9223372036854775809 - 3
$ go run . 9223372036854775807 "*" 3
$ go run . 1 "*" 1
1
$ go run . 1 "*" -1
-1
$
```

### Notions

- [Numeric Types](https://golang.org/ref/spec#Numeric_types)
- [Arithmetic Operators](https://golang.org/ref/spec#Arithmetic_operators)

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Advanced (editorial classification).
- **Tech stack:** Go toolchain, terminal and source-permitted packages.
- **Skills and concepts:** CLI argument validation, signed integer parsing, arithmetic operator dispatch, overflow checks and zero-divisor handling.
- **Prerequisites:** `atoi`, `printparams`, integer operators, `os.Args` and formatted output.
- **Expected learning outcomes:** Accept exactly two operands and one supported operator; suppress output for invalid inputs/overflow and emit the specified divide-by-zero or modulo-by-zero message.
- **Validation and edge cases:** Test wrong arity, malformed integer, invalid operator, all five operators, zero divisor and int-range boundaries. Its CLI integration aligns conceptually with Quest 07.

## Learning Resources

- [Go numeric types](https://go.dev/ref/spec#Numeric_types)
- [Go arithmetic operators](https://go.dev/ref/spec#Arithmetic_operators)
- [strconv.ParseInt reference](https://pkg.go.dev/strconv#ParseInt)

---

**Navigation:** [↑ Quest 6](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
