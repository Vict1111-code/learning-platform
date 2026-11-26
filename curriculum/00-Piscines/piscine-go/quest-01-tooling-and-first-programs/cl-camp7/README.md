## cl-camp7

### Instructions

"Be accurate"

Create a file `"\?$*'ChouMi'*$?\"` that will contain `01` and **nothing else**.

### Usage

```console
$ ls | cat -e
"\?$*'ChouMi'*$?\"$
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Shell metacharacters, literal quoting, escaping, filename creation and exact file bytes.
- **Prerequisites:** `cl-camp2`, shell quoting, redirection and special characters in filenames.
- **Expected learning outcomes:** Create the file whose name is specified literally in the original instructions and whose entire contents are exactly `01` with nothing else.
- **Validation and edge cases:** Inspect filename safely using shell quoting and verify the file contains only the two bytes `0` and `1` without a trailing newline.

## Learning Resources

- [Bash quoting](https://www.gnu.org/software/bash/manual/html_node/Quoting.html)
- [Bash redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
