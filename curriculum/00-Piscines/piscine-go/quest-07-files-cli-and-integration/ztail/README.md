## ztail

### Instructions

Write a program that behaves like a simplified `tail` command that takes at least one file as an argument.

The only option to be handled is `-c` and will be used in all the tests as the first argument, with positive values.

For this program the `os` package can be used.

Handle the errors by returning a non-zero exit status but process all the files.

If several files are given, print a newline and the file name between each one of them (see below).

### Usage

If `file1.txt` & `file2.txt` contains :

```
abcdefghijklmnopqrstuvwxyz

```

**Note** that the files above end with a new line.

Normal cases :

```console
$ go run . -c 4 file1.txt
xyz
$ go run . -c 4 file1.txt file2.txt
==> file1.txt <==
xyz

==> file2.txt <==
xyz
$
```

Error cases :

```console
$ go run . -c 4 file1.txt nonexisting1.txt file2.txt nonexisting2.txt
==> file1.txt <==
xyz
open nonexisting1.txt: no such file or directory

==> file2.txt <==
xyz
open nonexisting2.txt: no such file or directory
$ echo $?
1
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Advanced (editorial, not official).
- **Tech stack:** Go, terminal, standard libraries only where the original task allows.
- **Skills and concepts:** Tail-byte extraction, handling `-c` positive values, multiple files, file headers, error aggregation and nonzero process exit.
- **Prerequisites:** `cat`, `displayfile`, byte slicing, file reading, `os.Args`, errors and exit codes.
- **Expected learning outcomes:** Print the final N bytes of each named file and process all files even when some reads fail, returning nonzero exit status for errors.
- **Validation and edge cases:** Test one/multiple files, shorter files, missing files between valid inputs and header formatting. Source examples show byte-count/output inconsistencies; assess against authoritative tests before normalizing.

## Learning Resources

- [os.ReadFile reference](https://pkg.go.dev/os#ReadFile)
- [os.Exit reference](https://pkg.go.dev/os#Exit)
- [io reference](https://pkg.go.dev/io)

---

**Navigation:** [↑ Quest 7](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
