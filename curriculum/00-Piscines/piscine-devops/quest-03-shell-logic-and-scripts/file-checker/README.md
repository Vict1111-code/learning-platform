## file-checker

### Instructions

In this exercise you will make a script `file-checker.sh` that will check the status of a given file using if statements.

Your script should make the following checks:

- File exists.

- File is readable.

- File is writable.

- File is executable.

It should output the status as in the example in the usage.

You should also handle what to do when no file is provided. The use of `test` command is not allowed for this exercise.

### Usage

```console
$ ./file-checker.sh file.txt
File exists
File is readable
File is not writable
File is not executable
$ ls -l file.txt
-r--r--r-- 1 user user 0 Jan 12 08:26 file.txt
$ ./file-checker.sh notExistingFile
File does not exist
$ ./file-checker.sh
Error: No file provided
$
```

### Hints

[bash conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html) can be used to solve this exercise. When using those expressions, you only need to take into account it's default behavior.

For example for `script.sh`:

```bash
#!/usr/bin/env bash

if [ -s $1] ; then
    echo "File size greater than 0"
fi
```

And its output:

```console
$ ./script.sh file.txt
File size greater than 0
$
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`greatest-of-all`](../greatest-of-all/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** File permission tests without the `test` command.

### Implementation milestones

1. Check exists, readable, writable, executable with `[[ ]]`.
2. Handle a missing argument.

### Independent test matrix

- [ ] Output lines match the usage for each permission set.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/file-checker); original Git blob `1682c6cf0466411dc973e6e249efde50180751e9`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
