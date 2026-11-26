## cl-camp3

### Instructions

"start looking ..."

Create a file `look`, which will look for and show, in the current directory and its sub-folders:

- everything that starts with an `a` or,
- all the files ending with a `z` or,
- all files starting with `z` and ending with `a!`.

### Hint

Read the `find` man...

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Recursive filesystem search, filename predicates, pattern matching and grouped alternatives.
- **Prerequisites:** Shell navigation, basic globbing, files/directories and the `find` command.
- **Expected learning outcomes:** Create file `look` with a command searching the current tree for names beginning with `a`, files ending in `z`, or files beginning with `z` and ending with `a!`, consistent with the original distinction between entries and files.
- **Validation and edge cases:** Test nested directories and multiple matching rules; confirm searches start from the current directory and nonmatching files are excluded.

## Learning Resources

- [GNU find manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)
- [Bash pattern matching](https://www.gnu.org/software/bash/manual/html_node/Pattern-Matching.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
