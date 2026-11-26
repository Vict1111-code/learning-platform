## plus

### Instructions

In this exercise, you will make a script `plus.sh` that will take two arguments from the command line, add them and output the result.

### Usage

```console
$ ./plus.sh 2 3
5
$
```

### Hints

Here are some commands that you can combine to find the solution:

- `expr`: this command evaluates an expression and outputs the result.

- `command substitution - $(...)`: this command can be used to interpolate the output of running a command into a string. You can replace the ellipsis with your command.

You could use `expr` like this:

```console
$ expr 2 - 2
0
$
```

And `$(...)` like this:

```console
$ echo "This is the content of a file: $(cat file.txt)"
This is the content of a file: <content of the file>`
$
```

### References

- [expr](https://www.gnu.org/software/coreutils/manual/html_node/expr-invocation.html#expr-invocation).

- [command substitution](https://www.gnu.org/savannah-checkouts/gnu/bash/manual/bash.html#Command-Substitution).


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`comparator`](../comparator/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Arithmetic with `expr` or `$(( ))`.

### Implementation milestones

1. Add the two arguments and print the result.

### Independent test matrix

- [ ] Negative numbers.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [coreutils — expr](https://www.gnu.org/software/coreutils/manual/html_node/expr-invocation.html)
- [Bash — Shell arithmetic](https://www.gnu.org/software/bash/manual/html_node/Shell-Arithmetic.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/plus); original Git blob `4d61e70545911ff73a16eaa372e4c6b462426346`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
