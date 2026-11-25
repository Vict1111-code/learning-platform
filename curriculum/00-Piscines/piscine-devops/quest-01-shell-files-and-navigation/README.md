# Quest 1 — Shell, files and navigation

> Recommended editorial sequence, **not** official Galaxy unlock order. Each exercise folder holds the exact official statement from [`01-edu/public@cf255dd8`](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects). Per-exercise learning guides are **not written yet**; validators report them as missing sections until added.

Create, find, read and redirect files from the command line, writing each answer as a small shell script.

## Prerequisites

A Linux or macOS terminal. No programming background needed.

## Learning objectives

Navigate the filesystem, use `ls`, `find`, `cat`, `head`, `tail`, pipes and redirection, and read JSON with command-line tools.

## Exercise sequence

1. [`hello-devops`](./hello-devops/README.md) — > Watch the videos: > > - [Shell and Terminal](https://www.youtube.com/watch?v=6IFFfRF3ZFo) > - [Common shell…
2. [`file-struct`](./file-struct/README.md) — Create the files and directories so that when you use the command `tree` below, the output will look like this:
3. [`strange-files`](./strange-files/README.md) — Create the following files:
4. [`change-struct`](./change-struct/README.md) — You need to rearrange the file structure that you created earlier in the "file-struct" exercise.
5. [`find-files`](./find-files/README.md) — "start finding ..."
6. [`find-files-extension`](./find-files-extension/README.md) — Create a file `find-files-extension.sh`, which will look, from the current directory and its sub-folders for:
7. [`count-files`](./count-files/README.md) — Create a file `count-files.sh`, which will print the number **(and only the number)** of regular files and folders…
8. [`right`](./right/README.md) — Create a file `right.sh` where you write a shell command that lists all the files in the current directory except…
9. [`left`](./left/README.md) — Create a file `left.sh` that will pass the content of a file `facts` to a command that will return the number of…
10. [`skip-lines`](./skip-lines/README.md) — Write a command line in a `skip-lines.sh` file that prints the result of a `ls -l` skipping every even line,…
11. [`head-and-tail`](./head-and-tail/README.md) — Create the script `head-and-tail.sh` which will show the first and last lines of the file `HeadTail.txt`
12. [`better-cat`](./better-cat/README.md) — Create a script `better-cat.sh` that will behave similarly to the `cat` command, but with additional functionality.
13. [`custom-ls`](./custom-ls/README.md) — Create the script `custom-ls.sh` which will create an alias `custom-ls`.
14. [`master-the-ls`](./master-the-ls/README.md) — Create a script `master-the-ls.sh`, that will do the following:
15. [`file-details`](./file-details/README.md) — Create a script `file-details.sh`, which will allow you to see the files inside the folder `hard-perm`, this way:
16. [`file-researcher`](./file-researcher/README.md) — Create a file `file-researcher.sh`, which will look in the `file-researcher/facts.txt` file for the following:
17. [`largest`](./largest/README.md) — Crate a script `largest.sh` that will look for, and display on the console, the seven biggest files in the current…
18. [`json-researcher`](./json-researcher/README.md) — Create the script `json-researcher.sh` which will show the "name" and the "power" of the superhero with `id: 1`
19. [`remake`](./remake/README.md) — Create a file `remake.sh`, which will take one argument, the relative path of a directory, and will create new files…
20. [`append-output`](./append-output/README.md) — Create a shell script named `append-output.sh` that processes the content of an existing file and writes the result…
21. [`input-redirection`](./input-redirection/README.md) — In this exercise you will make a script `input-redirection.sh`. This script will read from an here document…

### Shared with another Piscine (not duplicated here)

- [`cl-camp3`](../../piscine-go/quest-01-tooling-and-first-programs/cl-camp3/README.md) — identical official statement, kept in the Go Piscine (Quest 1)
- [`cl-camp6`](../../piscine-go/quest-01-tooling-and-first-programs/cl-camp6/README.md) — identical official statement, kept in the Go Piscine (Quest 1)
- [`cl-camp8`](../../piscine-go/quest-01-tooling-and-first-programs/cl-camp8/README.md) — identical official statement, kept in the Go Piscine (Quest 1)

## Completion criteria

- [ ] Every exercise produces exactly the output and files named in its statement.
- [ ] You can explain each solution and the concepts it uses to a peer.
- [ ] You tested edge cases beyond the statement's examples.
