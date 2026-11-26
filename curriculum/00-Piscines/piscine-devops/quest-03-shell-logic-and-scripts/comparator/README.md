## comparator

### Instructions

Create a script `comparator.sh` which will accept only two numbers as arguments and it will verify if the first given argument is bigger, smaller or equal than the second given argument.
You must print the output like the example in usage.

### Usage

```console
$ ./comparator.sh 6 14
6 < 14
$ ./comparator.sh 29 3
29 > 3
$ ./comparator.sh 12 12
12 = 12
$ ./comparator.sh  8 9 9
Error: The script only works with two arguments!
$ ./comparator.sh  8 s
Error: Only two numeric arguments are acceptable!
$ ./comparator.sh  8
Error: The script only works with two arguments!
$
```

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`hard-conditions`](../hard-conditions/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Argument count checks and numeric comparison output.

### Implementation milestones

1. Reject anything but two arguments with the exact error.
2. Print `a < b`, `a > b` or `a = b`.

### Independent test matrix

- [ ] Wrong argument counts print the error.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Special parameters (`$?`, `$#`…)](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [Bash — Conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/comparator); original Git blob `aa13a2c87ce8f309a8063410303bd7983e5f9d81`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
