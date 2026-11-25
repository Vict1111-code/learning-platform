## quadchecker

### Instructions

This raid is based on the `quad` functions.

Create a program `quadchecker` that takes a `string` as an argument and displays the name of the matching `quad` and its dimensions.

- If the argument is not a `quad` the program should print `Not a quad function`.

- All answers must end with a newline (`'\n'`).

- If there is more than one `quad` matches, the program must display them all alphabetically ordered and separated by a `||`.

The solution should be submitted as follow:

```console
$ tree .
quadchecker
├── go.mod
└── main.go
```

### Usage

- If it's `quadA`

```console
$ ls -l
-rw-r--r-- 1 student student  nov 23 14:30 main.go
-rwxr-xr-x 1 student student  nov 23 19:18 quadchecker
-rwxr-xr-x 1 student student  nov 23 19:50 quadA
-rwxr-xr-x 1 student student  nov 23 19:50 quadB
-rwxr-xr-x 1 student student  nov 23 19:50 quadC
-rwxr-xr-x 1 student student  nov 23 19:50 quadD
-rwxr-xr-x 1 student student  nov 23 19:50 quadE
$ ./quadA 3 3 | go run .
[quadA] [3] [3]
$
```

- If it's `quadC 1 1` :

```console
$ ./quadC 1 1
A
$ ./quadD 1 1
A
$ ./quadE 1 1
A
$ ./quadC 1 1 | go run .
[quadC] [1] [1] || [quadD] [1] [1] || [quadE] [1] [1]
$
```

- If it's `quadC 1 2` :

```console
$ ./quadE 1 2
A
C
$ ./quadC 1 2
A
C
$ ./quadE 1 2 | go run .
[quadC] [1] [2] || [quadE] [1] [2]
$
```

- If it's not a quad function:

```console
$ echo 0 0 | go run .
Not a quad function
$ echo -n "o--o"$'\n'"|"$'\n'"o"
o--o
|
o$ echo -n "o--o"$'\n'"|"$'\n'"o" | go run .
Not a quad function
```

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

The [`quad`](../quad/README.md) raid (all five variants), reading standard input, string building and sorting. Comfort with building Go executables (`go build`) and Unix pipes.

### Skills, Tech Stack & Concepts

Go, `os.Stdin` / `bufio` / `io` reading, shape recognition by regenerating candidates, string comparison, alphabetical ordering of matches, exact output formatting (`[quadX] [w] [h]`, `||` separator, trailing newline), Unix pipelines.

### Suggested implementation milestones

1. Read the whole piped input; derive width (length of first line) and height (number of lines).
2. Re-implement or import the five quad generators so they return strings instead of printing.
3. Generate each candidate for the measured dimensions and compare with the input.
4. Collect all matches, keep them in alphabetical order and join with ` || `.
5. Print `Not a quad function` for empty, ragged, or unmatched input.

### Independent test matrix

- [ ] Each of `quadA`…`quadE` at several sizes is identified with correct dimensions.
- [ ] Ambiguous shapes (`1×1`, `1×2`) list **every** matching variant, alphabetically.
- [ ] Empty input, `0 0`, ragged lines and arbitrary text print `Not a quad function`.
- [ ] Output always ends with exactly one newline.

### Source and dependency caveats

The statement's examples pipe the output of separately built `quadA`…`quadE` binaries; build those from the earlier raid to test. Submission layout is `quadchecker/go.mod` and `quadchecker/main.go`.

### Learning Resources

- [Go `bufio` package](https://pkg.go.dev/bufio)
- [Go `io` package](https://pkg.go.dev/io)
- [Go `sort` package](https://pkg.go.dev/sort)
- [Original audit](./audit/README.md)
