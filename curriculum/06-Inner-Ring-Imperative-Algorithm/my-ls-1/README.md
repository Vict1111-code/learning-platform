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
- The use of the `os/exec` package is prohibited within the `my-ls` codebase.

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

> Editorial teaching and audit supplement only. The original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide is not a reference implementation or substitute assessment.

### Prerequisites

[Imperative Go](../../01-Imperative-Go/INDEX.md), Linux file permissions, symbolic links, directory iteration, CLI flags and path handling. Experience in the [AdminSys Linux track](../../05-AdminSys/INDEX.md) helps but is not an explicit project prerequisite.

### Skills, Tech Stack & Concepts

- **Required:** Reimplement Unix `ls` in **Go**, supporting `-l`, `-R`, `-a`, `-r`, `-t` and combined/interspersed flags.
- **Allowed packages:** `fmt`, `os`, `os/user`, `strconv`, `strings`, `syscall`, `time`, `math/rand`, `errors`, `io/fs`. **`os/exec` is forbidden**; do not invoke system `ls` internally.
- **Semantics:** Correct ordering across directories/files, long `-l` output matching the real command, recursive headings, timestamps, user/group names, symlink formatting and trailing slash behavior.

### Suggested implementation milestones

1. Parse flags/operands, including clustered and repeated flags; decide how to treat the literal argument `-`.
2. Build directory listing and stable sorting with options `-a`, `-r` and `-t`; handle multiple operands and errors.
3. Implement long formatting by reading filesystem metadata, permissions, ownership, timestamps and symbolic link targets without using `os/exec`.
4. Implement recursive traversal **from the start** to match the source hint, taking care with symlinked directories and argument-specific trailing slashes.
5. Create temporary file trees with controlled timestamps, symlinks, same-name collisions and repeated separators; compare output byte-for-byte against the host `ls` where the audit requires exactness.
6. Execute the [peer audit](./audit/README.md), including special handling of `/dev`, `/usr/bin`, symlink slash variants and the `-alRrt` combination.

### Independent test matrix

- [ ] No-argument output and explicit file/directory operands match system `ls` ordering.
- [ ] All five mandatory flags work individually and in combinations; `-l` formatting matches the host.
- [ ] Recursive listings, hidden files, time-sorting and reverse ordering match specified cases.
- [ ] Symlink-to-file and symlink-to-directory behavior differs appropriately with and without a trailing slash.
- [ ] Repeated slashes and a path named `-` are handled as in the original audit.
- [ ] `os/exec` is not imported; every import is in the original allowed set.
- [ ] Colors, extra flags and the optional speed benchmark remain bonus goals.

### Source and dependency caveats

The audit compares against the **host system's** `ls`, whose locale, implementation, timestamp presentation, user database and symlink behavior may vary. The original explicitly exempts ACL permission markers in one `/dev` test. Do not silently copy CLI output from system `ls` through a subprocess: `os/exec` is expressly prohibited. Historical relative links to Good Practices are kept original; see the [reconstructed Go Good Practices](../../01-Imperative-Go/good-practices/README.md).

### Learning Resources

- [GNU ls manual](https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html)
- [Go os package](https://pkg.go.dev/os)
- [Go io/fs package](https://pkg.go.dev/io/fs)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Inner Ring Imperative Algorithm projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
