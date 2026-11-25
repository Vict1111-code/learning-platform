# Quest 2 — Permissions, users and environment

> Recommended editorial sequence, **not** official Galaxy unlock order. Each exercise folder holds the exact official statement from [`01-edu/public@cf255dd8`](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects). Per-exercise learning guides are **not written yet**; validators report them as missing sections until added.

Control permissions, executable files, environment and internal variables.

## Prerequisites

Quest 1.

## Learning objectives

`chmod`/`umask`, file ownership, users, environment variables and script variables.

## Exercise sequence

1. [`easy-perm`](./easy-perm/README.md) — Create a file `easy-perm.sh`, which will change the default permissions for the `example.txt` and `example2.txt`…
2. [`hard-perm`](./hard-perm/README.md) — Create a file `hard-perm.sh`, which will change the default permissions for the files and folders inside the folder…
3. [`file-details`](./file-details/README.md) — Formatting `ls` output for the `hard-perm` folder: permissions, date and name
4. [`auto-exec-bin`](./auto-exec-bin/README.md) — Create a file `auto-exec-bin.sh`, which will make a binary with the name `01exec` in `~/myBins` executable from any…
5. [`env-format`](./env-format/README.md) — Create a script `env-format.sh`, which will print the environment variables that have the following formats:
6. [`set-env-vars`](./set-env-vars/README.md) — Create a script `set-env-vars.sh`, which will allow you to set the following variables as environment variables and…
7. [`set-internal-vars`](./set-internal-vars/README.md) — Create a script `set-internal-vars.sh`, which will allow you to create and print the following variables.
8. [`details`](./details/README.md) — Create a script `details.sh` that does the following:
9. [`check-user`](./check-user/README.md) — In this exercise, you will create a script called `check-user.sh` that accepts two arguments and returns information…
10. [`dir-info`](./dir-info/README.md) — Create a script `dir-info.sh` that takes a directory path as input and calculates the total size of all the files in…

## Completion criteria

- [ ] Every exercise produces exactly the output and files named in its statement.
- [ ] You can explain each solution and the concepts it uses to a peer.
- [ ] You tested edge cases beyond the statement's examples.
