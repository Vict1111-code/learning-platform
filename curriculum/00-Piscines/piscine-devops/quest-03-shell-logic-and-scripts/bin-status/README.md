## bin-status

### Instructions

Create the script `bin-status.sh` that will return the exit status of last command.

- Expected output:

```console
$ true ; source ./bin-status.sh
0
$ false ; source ./bin-status.sh
1
$
```

### Hints

`$?` is a variable that holds the return value of the last executed command.
`echo $?` displays 0 if the last command has been successfully executed and displays a non-zero value if some error has occurred.
The bash sets `$?` To the exit status of the last executed process. By convention 0 is a successful exit and non-zero indicates some kind of error. It can be used to check if the previous command has been executed without any errors. If it has executed successfully then it stores 0. `$?` is also useful in shell scripts as a way to decide what to do depending on how the last executed command worked by checking the exit status.

```console
$ random-binary ; echo $?
<...>
<the exit status of random-binary>
$
```

The `source` command is used in Unix-like operating systems to execute commands from a specified file in the current shell environment. When the `source` command is used, the specified file is read by the shell and executed in the same environment as the caller, without creating a new subshell.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`joker-num`](../joker-num/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** `$?` and why the script must be `source`d to see the caller's last status.

### Implementation milestones

1. Print `$?`.

### Independent test matrix

- [ ] `true; source` → 0, `false; source` → 1.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Special parameters (`$?`, `$#`…)](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/bin-status); original Git blob `0e76a37af890606e4ea2bde3a138c4c91b577523`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
