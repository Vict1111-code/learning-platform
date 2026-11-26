## my-ls

### Objectives

- my-ls consists on creating your own `ls` command.

- The `ls` command shows you the files and folders of the directory specified after the command. By exclusion of this directory, it shows the files and folders of the present directory.

- The behavior of your `ls` must be identical to the original `ls` command with the following variations :
  - You must incorporate in your project at least the following flags of the `ls` command :
    - `-l`
    - `-R`
    - `-a`
    - `-r`
    - `-t`
  - Note that you can use various flags, in various ways, just like in `ls`.
  - When it comes to the `ls -l` display, it must be identical to the system command.
  - Other flags displays are up to you.

### Instructions

- Your project must be written in **Go**.
- The code must respect the [**good practices**](../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- fmt
- os
- os/user
- strconv
- strings
- syscall
- time
- math/rand
- errors
- io/fs

### Hint

- We strongly recommend that you account for the implications of the option `-R` from the very beginning of your code.

- The order that files and folders appear must be taken in consideration.

- We suggest that you consult the `ls` command manual.

### Usage

You can see how the `ls` command works, by using it on your terminal.

This project will help you learn about :

- Unix system
- Ways to receive data.
- Ways to output data.
- Manipulation of strings.
- Manipulation of structures.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

Go Piscine (especially files and CLI work in Quest 07) and [`go-reloaded`](../go-reloaded/README.md). Know how the system `ls` behaves: read `man ls` and experiment.

### Skills, Tech Stack & Concepts

Go with only the allowed packages (`fmt`, `os`, `os/user`, `strconv`, `strings`, `syscall`, `time`, `math/rand`, `errors`, `io/fs`), flag parsing in combined and separate forms (`-la`, `-l -a`), `os.Lstat` / `syscall.Stat_t` metadata, permission strings, owners/groups via `os/user`, symlinks, sorting by name and mtime, recursion with `-R`, column/total formatting identical to `ls -l`.

### Suggested implementation milestones

1. List one directory sorted by name like `ls`, hiding dot-files.
2. Parse flags `-a`, `-r`, `-t`, `-l`, `-R` in any combination and order, plus multiple path arguments.
3. Implement `-l`: mode string, link count, owner, group, size, date format (recent vs older than six months), symlink targets, `total` block count.
4. Implement `-R` with headers and blank lines exactly as `ls -R`.
5. Compare against the system `ls` on many directories, including device files and special permissions.

### Independent test matrix

- [ ] `my-ls`, `-a`, `-r`, `-t`, `-l`, `-R` and combinations match `ls` output on the same directories.
- [ ] Files and directories passed as arguments, plus non-existent paths, behave like `ls`.
- [ ] Symlinks, hidden files, setuid/sticky bits and `/dev` entries display correctly in `-l`.
- [ ] Unit tests cover sorting and formatting helpers.

### Source and dependency caveats

`ls` output depends on locale and platform; compare on the same Linux machine with `LC_ALL=C` when checking sort order. The statement links the shared [good practices](../good-practices/README.md).

### Learning Resources

- [GNU coreutils — `ls` invocation](https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html)
- [Go `io/fs` package](https://pkg.go.dev/io/fs)
- [Go `syscall` package](https://pkg.go.dev/syscall)
- [Go `os/user` package](https://pkg.go.dev/os/user)
- [Original audit](./audit/README.md)

---

**Navigation:** [↑ Imperative Go projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
