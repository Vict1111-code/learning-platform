## cl-camp5

### Instructions

"keep looking..."

Create a file `lookagain.sh`, which will look, from the current directory and its sub-folders for:

- all the files ending with `.sh`.

That command will only show the name of the files without the `.sh`.
The files will be in descending order (as shown in the below example).

### Usage

```console
$ ./lookagain.sh | cat -e
file3$
file2$
file1$
$
```

### Hint

A little `cut`ing might be useful...

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Recursive filename discovery, suffix removal, pipelines and descending-order sorting.
- **Prerequisites:** `cl-camp3`, filename patterns, `sort` and text-processing pipelines.
- **Expected learning outcomes:** Create `lookagain.sh` to find `.sh` files, display names without the `.sh` suffix, and sort them descending.
- **Validation and edge cases:** Test nested paths, multiple matches and no matches; check the intended handling of filenames with spaces against any original audit.

## Learning Resources

- [GNU find manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)
- [GNU sort manual](https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html)
- [GNU cut manual](https://www.gnu.org/software/coreutils/manual/html_node/cut-invocation.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
