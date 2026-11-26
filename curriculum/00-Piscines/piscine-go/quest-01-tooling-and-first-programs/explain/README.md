## explain

### Instructions

"So you want to play?"

"How did you do it?"

The commissioner thanks you for delivering the suspect. He now asks you how did you get onto his trail.

Write an `explain.sh` file that in this order:

- displays the first and last name of your key witness
- displays the interview number of this witness
- displays the colour and the make of the car of the main suspect
- displays the names of the 3 other main suspects that were not arrested (in alphabetical order of their last name)

### Usage

```console
$ ./explain.sh | cat -e
FirstNameOfWitness LastNameOfWitness$
123456$
Red Ferrari$
FirstNameOfSuspect1 LastNameOfSuspect1$
FirstNameOfSuspect2 LastNameOfSuspect2$
FirstNameOfSuspect3 LastNameOfSuspect3$
$
```

### Hint

"The answers in the usage are obviously there for formatting only, but you obviously knew that already... or did you? :) "


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`now-get-to-work`](../now-get-to-work/README.md): you must already have solved the mystery in the `01-edu/the-final-cl-test` repository, because this exercise asks you to explain how you found the suspect.

## Skills, Tech Stack & Concepts

- **Tech stack:** Bash, `grep`, `head`/`tail`, `sed`/`awk`, `sort`.
- **Skills and concepts:** Turning the commands you used interactively into a reproducible script; extracting exact fields from text files; alphabetical sorting by last name; exact output format checked with `cat -e`.

### Implementation milestones

1. Re-trace your investigation and note which file and line gave each answer.
2. Print the witness's first and last name, then the interview number.
3. Print the car colour and make, then the three other suspects sorted by **last name**.
4. Make `explain.sh` executable and check every line ending with `./explain.sh | cat -e`.

### Independent test matrix

- [ ] Exactly six lines in the order the statement lists them.
- [ ] Suspects are ordered by last name, not first name.
- [ ] No extra spaces or blank lines (`cat -e` shows `$` only at line ends).

## Learning Resources

- [GNU grep manual](https://www.gnu.org/software/grep/manual/grep.html)
- [GNU sort invocation](https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html)
- [The Linux Command Line (free book)](https://linuxcommand.org/tlcl.php)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/explain); original Git blob `d35dce509702e84711c9a89ffcd1b38b5eb7c96e`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
