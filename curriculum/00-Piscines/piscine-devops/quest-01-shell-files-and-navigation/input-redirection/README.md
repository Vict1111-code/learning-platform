## Input redirection

### Instructions

In this exercise you will make a script `input-redirection.sh`.
This script will read from an here document (`heredoc`).
Usually this technique is used to programmatically generate scripts or configuration files receiving some multiline input.

The script will create a file `show-info.sh` that will run the command `cat` with `-e` as argument.
The input to `cat` will be passed using `heredoc`. Running `show-info.sh` will output some useful information about three common environment variables.

> Watch the videos:
>
> - https://www.youtube.com/watch?v=oJwZgefy8nA

> The environment variables are `PWD`, `PATH` and `USERNAME`.

### Usage

- First generate the script programmatically:

```console
$ ./input-redirection.sh
$
```

- Then run the generated script:

```console
$ bash ./show-info.sh
The current directory is: current/path/example$
The default paths are: /first_path:/second_path:/third_path$
The current user is: your_name$
$
```

### Hints

You will need to mix more than one redirection tool:

- `>` will be useful to create `show-info.sh`.
- `<<` is the `heredoc` redirection.

- To start playing with `heredoc` you can try `wc -l <<EOF`, type some random things, then write `EOF` on a new line and press `Enter`.

- Don't forget you can use `echo` to write into `show-info.sh`.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`append-output`](../append-output/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Here-documents and generating scripts.

### Implementation milestones

1. Write `show-info.sh` from a heredoc that runs `cat -e` on text using `PWD`, `PATH` and `USERNAME`.
2. Decide whether the variables expand when generating or when running (quoting the delimiter changes this).

### Independent test matrix

- [ ] `show-info.sh` is created and executable.
- [ ] Its output matches the statement.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)
- [Bash — Quoting](https://www.gnu.org/software/bash/manual/html_node/Quoting.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/input-redirection); original Git blob `a564f37d2a7b18ea51c39bc87d87e9c29234e28c`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
