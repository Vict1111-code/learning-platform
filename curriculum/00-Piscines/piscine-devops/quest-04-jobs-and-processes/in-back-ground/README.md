## in-back-ground

### Instructions

Create a script named `in-back-ground.sh` that executes a job in the background with the following behavior:

1. Run the `cat` command on the file [facts](./facts).
2. Pipe the output of `cat` into the `grep` command to search for the string `"moon"`.
3. If the `grep` command succeeds (i.e., it finds a line containing `"moon"`):
   - Append the message `"The moon fact was found!"` to the file `output.txt`.
   - Also, print the matching line to **stdout**.
4. If the `grep` command does not find the string, the file `output.txt` should not be created.

You must do all these steps running only one job and using the command `nohup`!

Expected output:

```console
$ ls
facts in-back-ground.sh
$ ./in-back-ground.sh
nohup: redirecting stderr to stdout
- Australia is wider than the moon. The moon sits at 3400km in diameter, while Australia's diameter from east to west is almost 4000km.
$ ls
facts in-back-ground.sh output.txt
$ cat output.txt
The moon fact was found!
$
```

```console
$ ./in-back-ground.sh   # If the string isn't found
nohup: redirecting stderr to stdout
$ ls
facts in-back-ground.sh
$ cat output.txt
cat: output.txt: No such file or directory
$
```

> In order to test your solution, you need to create your own `facts` file. This file must not be submitted!

### Hints

The `nohup` command is used to run a command in the background, even if you close the terminal or log out of the system. When a command is run with nohup, it ignores the "SIGHUP" signal, which is sent to processes when the terminal they are running in is closed.

For example, to run the `ls` command in the background with `nohup`, you can use the following command:

```console
$ nohup ls &
```

This will run the "ls" command in the background, and ignore the "SIGHUP" signal. The "&" symbol puts the "ls" command in the background, allowing the terminal to continue accepting input while the "ls" command is running.

In a Unix-like shell, stdin, stdout, and stderr are three standard streams that are used to communicate with a program or process.

- `stdin` (standard input) is a stream of data that a program or process reads from. By default, stdin is the keyboard, but it can be redirected to read from a file or the output of another command.

- `stdout` (standard output) is a stream of data that a program or process writes to. It can be redirected to write to a file or to the input of another command using the `>` operator.

- `stderr` (standard error) is a stream of data that a program or process writes to for error messages and other diagnostic output. It can also be redirected to write to a file or to the input of another command using the `2>` operator.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`burial`](../burial/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** `nohup`, pipelines and conditional output in a single background job.

### Implementation milestones

1. Run one `nohup` job that greps `facts` for `moon`.
2. On success append the message to `output.txt` and print the match.
3. Create no file when nothing matches.

### Independent test matrix

- [ ] With and without a moon line in your own `facts` file.

### Original audit and source boundaries

**Note:** The statement links `./facts`, but the official subject provides no such file; create your own test file and do not submit it (recorded in `KNOWN-UPSTREAM-LINK-GAPS.json`).

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [coreutils — nohup](https://www.gnu.org/software/coreutils/manual/html_node/nohup-invocation.html)
- [Bash — Job control basics](https://www.gnu.org/software/bash/manual/html_node/Job-Control-Basics.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/in-back-ground); original Git blob `017770e894a15bcde533557a39608a3c874b19b5`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
