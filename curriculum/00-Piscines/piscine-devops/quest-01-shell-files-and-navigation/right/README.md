## right

### Instructions

Create a file `right.sh` where you write a shell command that lists all the files in the current directory except those with the `.txt` extension, and save the resulting list into a file named `filtered_files.txt`. Check the example below:

### Usage

```console
$ ls
sample1.txt sample2 sample3.txt sample4
$ ./right.sh
$ cat filtered_files.txt
sample2
sample4
$
```

### Hints

`command1 | command2 > output_file`

Here, `command1` is the command that generates the output you want to parse, and `command2` is the command that parses the output. The output of `command2` will be redirected to the file `output_file` using the `>` operator.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`count-files`](../count-files/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Pipes and output redirection.

### Implementation milestones

1. List files, filter out `.txt` with `grep -v`, redirect to `filtered_files.txt`.

### Independent test matrix

- [ ] The output file holds exactly the non-`.txt` names.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Pipelines](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html)
- [Bash — Redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)
- [GNU grep manual](https://www.gnu.org/software/grep/manual/grep.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/right); original Git blob `337930b54b5d034c0f590371f7e5a0522ae98be9`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
