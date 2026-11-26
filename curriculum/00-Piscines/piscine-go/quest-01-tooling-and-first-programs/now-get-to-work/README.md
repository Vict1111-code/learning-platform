## now-get-to-work

### Instructions

"Something terrible happened"

clone this repo : [github.com/01-edu/the-final-cl-test](https://github.com/01-edu/the-final-cl-test)

Submit your solution in the file `my_answer.sh` that will print it when executed.

### Utilisation

```console
$ bash my_answer.sh | cat -e
John Doe$
$
```

### Hint

"You could combine `head` and `tail`s..."

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Unix shell, Bash, GitHub, GNU shell utilities; follow the original command constraints.
- **Skills and concepts:** Git clone, searching a separate repository, line-oriented shell filters, pipeline composition and exact stdout formatting.
- **Prerequisites:** `introduction`, `cl-camp1`, terminal navigation, Bash scripts, `head`, `tail` and pipes.
- **Expected learning outcomes:** Inspect the referenced `01-edu/the-final-cl-test` repository and create `my_answer.sh` that derives the required line from its contents; do not merely hardcode the example output.
- **Validation and edge cases:** Confirm `bash my_answer.sh | cat -e` matches the source example (`John Doe$`). The remote GitHub repository's README was retrieved, but the exact data-file path and reproducibility have not been exhaustively validated.

### Portability and verification notes

The referenced GitHub repository is public and its README states that it supplies the necessary information for this challenge. Since the expected answer may depend on the repository's files, inspect its contents rather than assuming a fixed filename or line number. The challenge's external repository remains an active dependency.

## Learning Resources

- [01edu source challenge repository](https://github.com/01-edu/the-final-cl-test)
- [GNU head reference](https://www.gnu.org/software/coreutils/manual/html_node/head-invocation.html)
- [GNU tail reference](https://www.gnu.org/software/coreutils/manual/html_node/tail-invocation.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
