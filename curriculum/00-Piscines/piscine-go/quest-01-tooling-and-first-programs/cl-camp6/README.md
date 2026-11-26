## cl-camp6

### Instructions

"Now, do your inventory"

Create a file `countfiles.sh`, which will print the number **(and only the number)** of regular files and folders contained in the current directory and its sub-folders (the current directory must be included in the count):

### Usage

```console
$ ./countfiles.sh | cat -e
12$
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Recursive counting, `find` type predicates, pipelines and exact numeric output.
- **Prerequisites:** `cl-camp3`, regular files versus directories and shell counting operations.
- **Expected learning outcomes:** Create `countfiles.sh` to print only the number of regular files and directories in the current tree, counting the current directory.
- **Validation and edge cases:** Test empty and nested directories, regular files and symbolic links; only regular files and directories are explicitly included.

## Learning Resources

- [GNU find manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)
- [GNU wc manual](https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
