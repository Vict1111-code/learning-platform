## cl-camp1

### Instructions

A little voice speaks in your head:

"Now that you know who you are. You need to remember what you can do..."

The instincts are coming back...

Put in a file `mastertheLS` the command line that will:

- list the files and directories of the current directory.
- Ignore the hidden files, the "." and the "..".
- Separate the results with commas **only**.
- Order them by ascending order of access time (the newest first).
- Have the directories ends with a `/`.

### Hint

Read the man...

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Inspect files using `ls`, sort by access time, print comma-separated names and mark directories.
- **Prerequisites:** Bash terminal basics, directory navigation, `ls` options and file metadata.
- **Expected learning outcomes:** Write a command line in `mastertheLS` satisfying the exact original ordering and display requirements; this is a shell command challenge, not a Go syntax exercise.
- **Validation and edge cases:** Check directories, files, no hidden entries, separators, trailing slashes and access-time sorting; access times can change during inspection.

## Learning Resources

- [GNU ls manual](https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html)
- [GNU ls sort and formatting](https://www.gnu.org/software/coreutils/manual/html_node/Sorting-the-output.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
