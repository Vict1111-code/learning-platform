## master-the-ls

### Instructions

Create a script `master-the-ls.sh`, that will do the following:

- list the files and directories of the current directory.
- Ignore the hidden files, the current directory `.` and the parent directory `..`.
- Separates the results with commas.
- Order them by ascending order of access time (the newest first).
- Have the directories ends with a `/`.

### Hints

Here are some Commands that can help you:

- `tr`. Translate characters: run replacements based on single characters and character sets.
  - Replace all occurrences of a character in a file, and print the result:
    `tr {{find_character}} {{replace_character}} < {{filename}}`

```console
$ cat uid.txt
My
UID
is
1000
$ tr "\n" " " < uid.txt
My UID is 1000
$
```

- `ls`. List directory contents.
- `sed`. Edit text in a scriptable manner.

```console
$ cat text.txt
unix is a great os. unix is opensource. unix is a free os.
$ sed 's/unix/linux/' text.txt
linux is a great os. unix is opensource. unix is a free os.
$
```

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!

### References

- [tr](https://www.gnu.org/software/coreutils/tr).
- [ls](https://www.gnu.org/software/coreutils/ls).
- [sed](https://www.gnu.org/software/sed/manual/sed.html).


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`custom-ls`](../custom-ls/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Combining `ls` options with `tr` to format output.

### Implementation milestones

1. List without hidden entries, sorted by access time (newest first), directories ending in `/`.
2. Join with commas only.

### Independent test matrix

- [ ] Compare your output with the statement using `| cat -e` so stray spaces and missing newlines show up.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [coreutils — ls](https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html)
- [coreutils — tr](https://www.gnu.org/software/coreutils/manual/html_node/tr-invocation.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/master-the-ls); original Git blob `29d34c79b603a0c9027e0e963643fe26c0640797`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
