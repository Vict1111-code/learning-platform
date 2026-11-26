## auto-exec-bin

### Instructions

Create a file `auto-exec-bin.sh`, which will make a binary with the name `01exec` in `~/myBins` executable from any working directory.

You can use any binary from your choice to test your script.

> You can pick any binary for the tests!

Expected Output:

```console
$ ls -l ~/myBins # the binary
01exec
$ 01exec
error: command not found: 01exec
$ source ./auto-exec-bin.sh
$ 01exec
Hello 01 Scripting Pool
$ cd /{random-path} && 01exec
Hello 01 Scripting Pool
$
```

### Hints

`PATH` environment variable is a variable where the shell search for the binaries for the execution.

When you put a command the shell will search for binary in `PATH` folders

![auto binary exec](resources/auto-exec-diagram.png)

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`hard-perm`](../hard-perm/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** `PATH`, executable bits and why the script is `source`d.

### Implementation milestones

1. Make `~/myBins/01exec` executable.
2. Prepend `~/myBins` to `PATH` in the script.

### Independent test matrix

- [ ] After `source`, `01exec` runs from any directory.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Environment](https://www.gnu.org/software/bash/manual/html_node/Environment.html)
- [coreutils — chmod](https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/auto-exec-bin); original Git blob `a2b6cf6e87d32b2d443ec870dae2f70a8a7be5d6`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
