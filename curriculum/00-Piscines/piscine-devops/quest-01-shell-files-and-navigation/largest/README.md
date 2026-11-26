## largest

### Instructions

Crate a script `largest.sh` that will look for, and display on the console, the seven biggest files in the current directory (including subdirectories) in a specific format.

The script will also have to find and take into account hidden files.

### Usage

Here is an example of how to use the script:

```console
$ tree -ha
[4.0K]  .
├── [4.0K]  d1
│   ├── [4.0K]  d1-1
│   ├── [   2]  f1-1
│   ├── [  27]  f1-2
│   ├── [  24]  f1-3
│   ├── [  24]  f1-4
│   ├── [   3]  f2-1
│   ├── [  34]  f2-2
│   ├── [  38]  f2-3
│   └── [  87]  .hf1-1
├── [   5]  f1
├── [  18]  f2
└── [  34]  f3

2 directories, 11 files
$ bash largest.sh | cat -e
   87 | ./d1/.hf1-1$
    5 | ./f1$
    3 | ./d1/f2-1$
   38 | ./d1/f2-3$
   34 | ./d1/f2-2$
   34 | ./f3$
    2 | ./d1/f1-1$
$
```

> The output needs to be formatted as the example shown above.

### Hints

- `awk` might be handy.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`file-researcher`](../file-researcher/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Finding the biggest files including hidden ones.

### Implementation milestones

1. Use `find` with sizes (or `du`) recursively, sort descending, keep seven.

### Independent test matrix

- [ ] Hidden files are included.
- [ ] Output format matches the example.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [GNU find manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)
- [coreutils — sort](https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html)
- [coreutils — du](https://www.gnu.org/software/coreutils/manual/html_node/du-invocation.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/largest); original Git blob `fd32dfc686eb0afa0b9d9df7125b97e3ab00419a`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
