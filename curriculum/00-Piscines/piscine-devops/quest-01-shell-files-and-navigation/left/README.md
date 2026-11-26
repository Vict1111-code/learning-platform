## left

### Instructions

Create a file `left.sh` that will pass the content of a file `facts` to a command that will return the number of lines in that file.

### Usage

```console
$ ./left.sh
21
```

### Hints

To pass the content of a file to a command in a shell, you can use the `<` operator followed by the name of the file. For example, to pass the content of a file named `input.txt` to the `cat` command, you can use the following command:

`cat < input.txt`

The `wc` command is a utility in Unix-like operating systems that is used to count the number of lines, words, and bytes in a file or group of files. The `-l` option tells `wc` to only print the line count for each file.

For example, if you have a file called `file.txt` and you want to count the number of lines in the file, you can use the following command:

`wc -l file.txt`

This will print the line count for `file.txt`.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`right`](../right/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Input redirection with `<`.

### Implementation milestones

1. Pass `facts` to `wc -l` using `<` so only the number prints.

### Independent test matrix

- [ ] Output is just the number (no file name).

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)
- [coreutils — wc](https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/left); original Git blob `614b3ccd621dabd5d19e9b5d274d73f18e5f8ba1`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
