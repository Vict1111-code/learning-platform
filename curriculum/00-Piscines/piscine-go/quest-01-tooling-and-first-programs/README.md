# Quest 1 — Tooling and first programs

## Prerequisites

Basic computer use, a terminal, a text editor, Git and a GitHub account. The introduction guides learners through setup and secure authentication.

## Learning objectives

Start with a GitHub-hosted repository and Bash basics, then progress through shell/JSON tasks and introductory Go programs. The `introduction` README is a GitHub adaptation; it retains the original Gitea instructions in a historical appendix for source traceability.

## Required exercise order (not alphabetical)

1. [`introduction`](./introduction/README.md) — set up Git and GitHub, clone your repository, create and test `hello.sh`, then commit and push your first file.
2. [`to-git-or-not-to-git`](./to-git-or-not-to-git/README.md) — download a public superhero JSON dataset and use Bash with `jq` to retrieve the name, power and gender of record 170; the historical 01edu course-domain prompt is retained.
3. [`who-are-you`](./who-are-you/README.md) — query superhero ID 70 (Batman) from public JSON; preserve the original quoted-output format.
4. [`now-get-to-work`](./now-get-to-work/README.md) — clone and inspect the verified public `01-edu/the-final-cl-test` GitHub repository; use shell text tools.
5. [`explain`](./explain/README.md) — write `explain.sh` that reproduces how you solved the `now-get-to-work` mystery (witness, interview, car, other suspects).
6. [`teacher`](./teacher/README.md) — write `teacher.sh` that finds the key interview number in any `mystery` folder variant and prints the evidence.
7. [`make-it-better`](./make-it-better/README.md) — construct the required Unix directory entries, permissions and timestamps and package only `done.tar`.
8. [`cl-camp1`](./cl-camp1/README.md) — complete the original instructions; review any assessment materials provided with the task.
9. [`cl-camp2`](./cl-camp2/README.md) — complete the original instructions; review any assessment materials provided with the task.
10. [`cl-camp3`](./cl-camp3/README.md) — complete the original instructions; review any assessment materials provided with the task.
11. [`cl-camp4`](./cl-camp4/README.md) — use `HERO_ID` to retrieve nested relatives data from the public superhero dataset.
12. [`cl-camp5`](./cl-camp5/README.md) — complete the original instructions; review any assessment materials provided with the task.
13. [`cl-camp6`](./cl-camp6/README.md) — complete the original instructions; review any assessment materials provided with the task.
14. [`cl-camp7`](./cl-camp7/README.md) — complete the original instructions; review any assessment materials provided with the task.
15. [`cl-camp8`](./cl-camp8/README.md) — complete the original instructions; review any assessment materials provided with the task.
16. [`git`](./git/README.md) — **audited project (Git Ready):** commits, history, tags, undoing changes, branching, merge conflicts, rebasing, remotes and bare repositories.
17. [`printalphabet`](./printalphabet/README.md) — print lowercase Latin letters and an exact newline.
18. [`printreversealphabet`](./printreversealphabet/README.md) — reverse the alphabet without casting.
19. [`printdigits`](./printdigits/README.md) — print decimal digits in sequence.
20. [`printstr`](./printstr/README.md) — output a string through a Go function.
21. [`printnbr`](./printnbr/README.md) — print all signed `int` values without converting to `int64`.
22. [`printprogramname`](./printprogramname/README.md) — inspect the actual executable name across Go build variants.

## Quest 01 learning stages

- **Stage A — GitHub and JSON:** `introduction`, `to-git-or-not-to-git`, `who-are-you`.
- **Stage B — Shell and repository operations:** `now-get-to-work`, `explain`, `teacher`, `make-it-better`, `cl-camp1`–`cl-camp8`, then the audited Git project `git`.
- **Stage C — First Go programs:** `printalphabet`, `printreversealphabet`, `printdigits`, `printstr`, `printnbr`, `printprogramname`.

## Completion criteria

- [ ] Implement all exercises and test edge cases.
- [ ] Understand all requirements and any accompanying assessment criteria.
- [ ] Explain the concepts and technical decisions without a reference solution.

## Learning resources

- [A Tour of Go](https://go.dev/tour/)
- [Go by Example](https://gobyexample.com/)
- [Go specification](https://go.dev/ref/spec)

## GitHub migration and portability status

- `introduction`, `to-git-or-not-to-git`, `who-are-you` and `cl-camp4` have independent GitHub/public-data instructions while retaining the historical course-specific text.
- `now-get-to-work` references the publicly accessible `01-edu/the-final-cl-test` repository. The repository README is accessible, but the exercise's complete data-file path and end-to-end solution workflow still need independent verification.
- `make-it-better` requires Unix filesystem modes, modification times and `tar`; GitHub source-file tracking cannot preserve that metadata fully, so construct and submit `done.tar` in a compatible Unix/GNU environment.
- `cl-camp1`–`cl-camp8` are shell exercises, **not Go programming exercises**. Follow their original shell commands and output contracts.
- GitHub repository submission is not a replacement for an official 01edu grading workflow; do not claim a GitHub push triggers the historical course assessment.

