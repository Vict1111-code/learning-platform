## find-files

### Instructions

"start finding ..."

Create a file `find-files.sh`, which will look for and show, in the current directory and its sub-folders:

Any entry that starts with an `a` and regular files ending with a `z`

- You can use this for testing: https://assets.01-edu.org/devops-branch/find-files-example.zip

- What to use : `find`

- The output should be exactly like the example below but with the expected name

```console
$pwd
<..>/find-files-example
$./find-files.sh
./folder2/zzzz
./folder3/asd
./folder3/sub-folder4/abc
./folder3/sub-folder4/a_correct
./folder3/sub-folder4/aefg
./folder3/asd 2
./folder3/ahmed
./folder1/aolder_lol
$
```

### Hints

`find` command is used to search and locate the list of files and directories based on conditions you specify for files that match the arguments:

```console
$find ~/
<all files and folders in the user home>
$find ~/ \( -type f \)
<all files in the user home>
$
```

You may need to use pipes `(|)` and the logical operator `&&`.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`change-struct`](../change-struct/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** `find` with name patterns, file types and `-o` (or).

### Implementation milestones

1. Match entries starting with `a` (any type).
2. Match regular files ending with `z`.
3. Combine with `\(` … `-o` … `\)` and format as in the example.

### Independent test matrix

- [ ] Run inside the example archive; output lines match.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [GNU find manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/find-files); original Git blob `01e8047f892f0cb02b59f586d9fd98566b86043d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
