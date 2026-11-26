## teacher

### Instructions

"I need this report!"

"A **true teacher** does not jealously guard his mastery."

The commissioner was most impressed by the result of your answers.
He has now asked your help to create a training program that will be based on your report for the future police inspectors.

In a training folder, various folders `mystery` were prepared with some key differences in the data for each group of trainees.

To simplify your life as a teacher and as the answers will not be exactly the same in each `mystery` folder, you need to write a `teacher.sh` file that does the following:

- step 1, it isolates, into an environment variable and through a similar command that you used to find it, the number (**and only the number**) of the key interview that helped solved the mystery (Unlike the interview number, the path will not change across the `mystery` folders that will be tested, hence the command to find the interview is the same across all the `mystery` folders that will be tested).
- step 2, it prints the newly created environment variable.
- step 3, it prints what the interview contains.
- step 4, it prints the content of the environment variable MAIN_SUSPECT.

Now show them who is the boss...


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`explain`](../explain/README.md) and [`now-get-to-work`](../now-get-to-work/README.md).

## Skills, Tech Stack & Concepts

- **Tech stack:** Bash, `grep`, command substitution, environment variables (`export`), `cat`.
- **Skills and concepts:** Writing a script that works on **several** `mystery` folders whose data differ; capturing only a number into a variable; printing a file found through that variable; reading an existing environment variable (`MAIN_SUSPECT`).

### Implementation milestones

1. Find the command that isolates the key interview number, returning **only** the number.
2. Store it in an environment variable with command substitution and print it.
3. Print the content of the matching interview file.
4. Print `$MAIN_SUSPECT`.
5. Test against copies of the mystery folder with different data to make sure nothing is hard-coded.

### Independent test matrix

- [ ] Works unchanged in every `mystery` folder variant.
- [ ] Step 1 output is digits only.
- [ ] Steps run in the stated order with no extra output.

## Learning Resources

- [GNU Bash manual — Command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash manual — Environment](https://www.gnu.org/software/bash/manual/html_node/Environment.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/teacher); original Git blob `6071b65a67d35ada37fb1bd97a565390dc67f0ec`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
