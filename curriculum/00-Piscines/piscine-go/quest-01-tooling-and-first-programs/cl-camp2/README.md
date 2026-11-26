## cl-camp2

### Instructions

"keep training ..."

Create a file `r`, which shows `R` on a line when the `cat` command is executed

A line is a sequence of characters preceding the [end of line](https://en.wikipedia.org/wiki/Newline) character (`'\n'`).

### Usage

```console
$ cat -e r
R$
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Foundation (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Create exact file content and distinguish a final newline from a visible character.
- **Prerequisites:** Shell file creation, a text editor and `cat`.
- **Expected learning outcomes:** Create file `r` containing exactly `R` followed by one newline.
- **Validation and edge cases:** Verify with `cat -e r`; avoid spaces, blank lines and missing terminating newline.

## Learning Resources

- [GNU cat manual](https://www.gnu.org/software/coreutils/manual/html_node/cat-invocation.html)
- [Bash redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
