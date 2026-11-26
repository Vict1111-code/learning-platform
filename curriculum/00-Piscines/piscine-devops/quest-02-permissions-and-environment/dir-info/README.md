## dir-info

### Instructions

Create a script `dir-info.sh` that takes a directory path as input and calculates the total size of all the files in that directory and its subdirectories.

The script will output the size of the largest file, the size of the smallest file, and the average size of all the files in the directory.

The script will also output the name and size of all the files larger or equal than the average size and the name and size of all the files smaller than the average size.

### Usage

Here is an example of how to use the script:

```console
$ ./dir-info.sh
Enter directory path: .
Largest file: ./example1.tar (30000 bytes)
Smallest file: ./example2.sh (2 bytes)
Average file size: 1279 bytes
Files larger than average size (1279 bytes):
./example1.tar 30000
Files smaller than average size (1279 bytes):
./example3.sh 45
./example4 248
./example2.sh 2
```

> The output should be formatted as in the example above.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`check-user`](../check-user/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Reading input with `read`, file sizes with `stat`/`find`, and integer statistics.

### Implementation milestones

1. Prompt for a directory.
2. Collect sizes recursively; compute largest, smallest and average.
3. Print files at or above and below the average in the statement's format.

### Independent test matrix

- [ ] Average rounding matches the example.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Builtins (`read`, `declare`, `export`…)](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU find manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)
- [Bash — Shell arithmetic](https://www.gnu.org/software/bash/manual/html_node/Shell-Arithmetic.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/dir-info); original Git blob `882a30785bab812c7d1c267f61ca09db0af95b65`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
