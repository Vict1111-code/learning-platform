## cl-camp8

### Instructions

"pick your equipment"

Write a command line in a `skip.sh` file that prints the result of a `ls -l` skipping 1 line out of 2, starting with the **first** one.

### Hint

`awk` or `sed` can do the job.

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Pipelines, line filtering with `awk` or `sed`, and numbered output streams.
- **Prerequisites:** Basic `ls -l` output, shell pipes and text filters.
- **Expected learning outcomes:** Create `skip.sh` that emits every second line from `ls -l`, skipping the first line as required by the statement.
- **Validation and edge cases:** Inspect the effect of the `total` header in `ls -l`; use the exact unmodified command stream specified by the exercise.

## Learning Resources

- [GNU sed manual](https://www.gnu.org/software/sed/manual/)
- [GNU awk manual](https://www.gnu.org/software/gawk/manual/)
- [GNU ls manual](https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
