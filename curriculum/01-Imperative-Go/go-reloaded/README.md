## go-reloaded

Welcome back. Congratulations on your admission. We knew you would make it. Now it is time to get into projects.

### Objectives

In this project you will use some of your old functions made in your old repository. You will use them with the objective of making a simple text completion/editing/auto-correction tool.

One more detail. This time the project will be corrected by auditors. The auditors will be other students and you will be an auditor as well.

We advise you to create your own tests for yourself and for when you will correct your auditees.

### Introduction

- Your project must be written in **Go**.
- The code should respect the [**good practices**](../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

The tool you are about to build will receive as arguments the name of a file containing a text that needs some modifications (the input) and the name of the file the modified text should be placed in (the output). Next is a list of possible modifications that your program should execute:

- Every instance of `(hex)` should replace the word before with the decimal version of the word (in this case the word will always be a hexadecimal number). (Ex: "1E (hex) files were added" -> "30 files were added")
- Every instance of `(bin)` should replace the word before with the decimal version of the word (in this case the word will always be a binary number). (Ex: "It has been 10 (bin) years" -> "It has been 2 years")
- Every instance of `(up)` converts the word before with the Uppercase version of it. (Ex: "Ready, set, go (up) !" -> "Ready, set, GO!")
- Every instance of `(low)` converts the word before with the Lowercase version of it. (Ex: "I should stop SHOUTING (low)" -> "I should stop shouting")
- Every instance of `(cap)` converts the word before with the capitalized version of it. (Ex: "Welcome to the Brooklyn bridge (cap)" -> "Welcome to the Brooklyn Bridge")

  - For `(low)`, `(up)`, `(cap)` if a number appears next to it, like so: `(low, <number>)` it turns the previously specified number of words in lowercase, uppercase or capitalized accordingly. (Ex: "This is so exciting (up, 2)" -> "This is SO EXCITING")

- Every instance of the punctuations `.`, `,`, `!`, `?`, `:` and `;` should be close to the previous word and with space apart from the next one. (Ex: "I was sitting over there ,and then BAMM !!" -> "I was sitting over there, and then BAMM!!").
  - Except if there are groups of punctuation like: `...` or `!?`. In this case the program should format the text as in the following example: "I was thinking ... You were right" -> "I was thinking... You were right".
- The punctuation mark `'` will always be found with another instance of it and they should be placed to the right and left of the word in the middle of them, without any spaces. (Ex: "I am exactly how they describe me: ' awesome '" -> "I am exactly how they describe me: 'awesome'")
  - If there are more than one word between the two `' '` marks, the program should place the marks next to the corresponding words (Ex: "As Elton John said: ' I am the most well-known homosexual in the world '" -> "As Elton John said: 'I am the most well-known homosexual in the world'")
- Every instance of `a` should be turned into `an` if the next word begins with a vowel (`a`, `e`, `i`, `o`, `u`) or a `h`. (Ex: "There it was. A amazing rock!" -> "There it was. An amazing rock!").

### Allowed packages

- [Standard Go](https://golang.org/pkg/) packages are allowed.

### Usage

```console
$ cat sample.txt
it (cap) was the best of times, it was the worst of times (up) , it was the age of wisdom, it was the age of foolishness (cap, 6) , it was the epoch of belief, it was the epoch of incredulity, it was the season of Light, it was the season of darkness, it was the spring of hope, IT WAS THE (low, 3) winter of despair.
$ go run . sample.txt result.txt
$ cat result.txt
It was the best of times, it was the worst of TIMES, it was the age of wisdom, It Was The Age Of Foolishness, it was the epoch of belief, it was the epoch of incredulity, it was the season of Light, it was the season of darkness, it was the spring of hope, it was the winter of despair.
$ cat sample.txt
Simply add 42 (hex) and 10 (bin) and you will see the result is 68.
$ go run . sample.txt result.txt
$ cat result.txt
Simply add 66 and 2 and you will see the result is 68.
$ cat sample.txt
There is no greater agony than bearing a untold story inside you.
$ go run . sample.txt result.txt
$ cat result.txt
There is no greater agony than bearing an untold story inside you.
$ cat sample.txt
Punctuation tests are ... kinda boring ,what do you think ?
$ go run . sample.txt result.txt
$ cat result.txt
Punctuation tests are... kinda boring, what do you think?
```

This project will help you learn about :

- The Go file system(**fs**) API
- String and numbers manipulation

---

## Reconstruction learning guide — Quest 01: Go Reloaded

> **Editorial supplement:** All original 01edu instructions above are preserved verbatim. The audit in [`audit/README.md`](./audit/README.md) remains authoritative for the peer-review process; the suggestions below are additional learning and validation guidance rather than a reference solution.

### Prerequisite knowledge

- Go Piscine basics: command-line arguments, strings/runes, slices, functions, numeric conversion, conditionals and file reading/writing.
- Understand UTF-8 versus bytes when editing strings; know how to create reusable functions and manage text without losing intended whitespace.
- Git/GitHub workflow and the ability to run `go test ./...` for your own test package, subject to the original allowed-import rules.

### Skills, Tech Stack & Concepts

- **Tech stack:** Go, Go standard library, shell, file I/O, `go test`, Git.
- **Core skills:** Parse CLI input/output file arguments; build an ordered text-transformation pipeline; perform hexadecimal and binary conversion; apply case conversion to a word or a specified number of preceding words; process punctuation groups and paired apostrophes; apply the original article correction condition.
- **Engineering concepts:** Tokenization versus byte-by-byte processing; overlapping transformations and their order; Unicode-aware versus literal ASCII matching as required by source examples; error handling; reusable units with independent tests; deterministic CLI output.
- **Estimated level:** Early intermediate project after the Go Piscine (editorial, not an official 01edu difficulty label).

### Suggested implementation milestones (no solution code)

1. Read the full source specification and the peer-audit tests. Create a checklist of every transformation and accepted CLI behavior.
2. Implement a predictable input-file/output-file workflow with clear error handling. Test that the output file does not inadvertently overwrite the input when that is not intended.
3. Write independent tests for `(hex)` and `(bin)`, including multiple-digit values and neighboring punctuation.
4. Implement word case conversions and `(up, n)`/`(low, n)`/`(cap, n)` over the correct previous-word range, including the original examples.
5. Handle grouped punctuation, spacing, quotes and the source-specified `a` → `an` transformation without disrupting prior transformations.
6. Run the exact source examples and peer-audit scenarios; document your test coverage and any assumptions.

### Independent validation checklist

- [ ] `go run . input.txt output.txt` reads the supplied input and creates the requested output file.
- [ ] `1E (hex)` → `30`; `10 (bin)` → `2`.
- [ ] Single-word case modifiers and counted modifiers affect the correct preceding words.
- [ ] Punctuation groups such as `...`, `!!`, `!?` keep their intended grouping.
- [ ] Paired single quotes enclose one or multiple words without unwanted internal spaces.
- [ ] The original `a` to `an` examples are handled as specified by the subject; do not silently broaden or change the original English rule.
- [ ] Empty/whitespace-heavy files, repeated transformations and missing files have deliberate documented behavior.
- [ ] The source's **allowed Go packages** and the [official good-practices document](../good-practices/README.md) are respected.
- [ ] Tests demonstrate expected output without relying on a hard-coded copy of the source examples.

### Learning Resources

- [Go strings, bytes, runes and characters](https://go.dev/blog/strings)
- [Go standard library: strings](https://pkg.go.dev/strings)
- [Go standard library: strconv](https://pkg.go.dev/strconv)
- [Go standard library: os](https://pkg.go.dev/os)
- [Add a test (Go official tutorial)](https://go.dev/doc/tutorial/add-a-test)
- [Go testing package](https://pkg.go.dev/testing)
- [Official 01edu good practices](../good-practices/README.md)

**Original source:** [01-edu/public — go-reloaded](https://github.com/01-edu/public/blob/master/subjects/go-reloaded/README.md). Verified the original source text matches the locally preserved instruction block before this enrichment.

---

**Navigation:** [↑ Imperative Go projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
