## remake

### Instructions

Create a file `remake.sh`, which will take one argument, the relative path of a directory, and will create new files and directories in it. The new files and directories created must have the same name, permission and modification dates as shown in the example below.

If the number of given arguments is not one or if the directory given as argument does not exist, your script should print `Error` and exit with the status code 1.

Below the expected behavior of your script:

```console
$ ls -a given-path
. ..
$ bash remake.sh given-path
$ ls -ltr given-path
total 8
-r--r---w- 1 user user    0 Jan  1 00:01 ciao
drwxrwxrwx 2 user user 4096 Jan  2 00:01 mamma
-r-------- 1 user user    0 Jan  3 00:01 guarda
-rw-r---w- 1 user user    0 Jan  4 00:01 come
dr--r-x-w- 2 user user 4096 Jan  5 00:01 mi
-r---w---x 1 user user    0 Jan  6 00:01 diverto
$
```

### Hints

- `touch -t <file-path>` allows to specify the modification time in the format `[[CC]YY]MMDDhhmm[.ss]` instead of the current time for the file at `<file-path>`.

- it is possible to check whether a file or a directory exists with the following commands:

```bash
if [[ -d $DIRPATH ]]; then # for a directory
    echo "the $DIRPATH exists"
fi
```

```bash
if [[ -f $FILEPATH ]]; then # for a file
    echo "the $FILEPATH exists"
fi
```

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`json-researcher`](../json-researcher/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Creating files and folders with exact permissions and timestamps from a script; argument checks.

### Implementation milestones

1. Validate exactly one argument that is an existing directory, else print `Error` and exit with the given status.
2. Create each entry with `touch`/`mkdir`, set `chmod` and `touch -d` timestamps.

### Independent test matrix

- [ ] `ls -ltr` order and permissions match.
- [ ] Bad arguments print `Error`.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [coreutils — touch](https://www.gnu.org/software/coreutils/manual/html_node/touch-invocation.html)
- [coreutils — chmod](https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html)
- [Bash — Conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/remake); original Git blob `7e4bba3c572295f13b365f3cb9d29a1484f8e5d7`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
