## Count files

### Instructions

Create a file `count-files.sh`, which will print the number **(and only the number)** of regular files and folders contained in the current directory and its sub-folders (the current directory must be included in the count).

> Watch the videos:
>
> - [Wildcards](https://www.youtube.com/watch?v=DjBg8_ZtSDE)

### Usage

```console
$ ./count-files.sh | cat -e
12$
$
```

### Hints

Here are some Commands that can help you:

- `find`. Find files or directories under the given directory tree, recursively.

Find all php files in a directory:

```console
$ find . -type f -name "*.php"

./tec.php
./login.php
./index.php
```

- `wc` is a command line utility for printing newline, word and byte counts for files. It can return the number of lines in a file, the number of characters in a file and the number of words in a file. It can also be combine with pipes for general counting operations Count lines, words, and bytes.

Here is an example that counts the number of lines, words and bytes:

```console
$ cat example.md
this is a simple example
with two lines
$ wc -lwc example.md
 2  8 40 example.md
```

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!

### References

- [Find](https://manned.org/find).
- [wc](https://www.gnu.org/software/coreutils/wc).


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`find-files`](../find-files/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Counting files and folders with `find` and `wc -l`.

### Implementation milestones

1. Count regular files and directories recursively, including the current directory itself, as the statement requires.
2. Print only the number.

### Independent test matrix

- [ ] Compare your output with the statement using `| cat -e` so stray spaces and missing newlines show up.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [GNU find manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)
- [coreutils — wc](https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/count-files); original Git blob `bbc1e635afaaa8e9a5d2f657f625bbb5362669bb`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
