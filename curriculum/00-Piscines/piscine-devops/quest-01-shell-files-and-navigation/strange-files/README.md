## Strange Files

### Instructions

Create the following files:

- `firstFile` which contains `Random text inside!` and **nothing else**
- `"medium_File!"` which contains `Random text inside!` and **nothing else**
- `"\?$*'Hard_file'*$?\"` which contains `Random text inside!` and **nothing else**.

> Watch the videos:
>
> - [Escape Characters](https://www.youtube.com/watch?v=ZenUrQeHl7c)

### Usage

```console
$ ls | cat -e
"\?$*'Hard_file'*$?\"$
firstFile$
"medium_File!"$
$
```

### Hints

We come across files and folders name very regularly. In most of the cases file/folder names are related to the content of the file/folder and starts with numbers or letters. Alpha-Numeric file name are pretty common and very widely used, but this is not the case when we have to deal with file/folder name that has special characters in them.

Example of most common file names are:

```console
something.txt
alphanum21.txt
674659.txt
```

Examples of file names that have special characters:

```console
#121day.txt
some/file#.txt
*File$*.txt
```

When You create a file with some special character, you will need to `escape` those special characters in order to create that file.

A non-quoted backslash `\` is the escape character. The backslash `\` preceding a character tells the shell to interpret that special character literally.

Example:

If you want to create a file named `foo!\.txt` You have to escape the characters like so:

```console
$ touch foo\!\\.txt
```

- `ls`. List directory contents.
- `touch` used to create, change and modify timestamps of a file.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!

### References

- [ls](https://www.gnu.org/software/coreutils/ls).
- [touch](https://www.gnu.org/software/coreutils/touch).


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`file-struct`](../file-struct/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Quoting and escaping special characters in file names.

### Implementation milestones

1. Create `firstFile`.
2. Create `"medium_File!"` with the quotes as part of the name.
3. Create the hard file name with backslash, `?`, `$`, `*` and quotes escaped.
4. Each file contains `Random text inside!` and nothing else.

### Independent test matrix

- [ ] `ls | cat -e` matches the statement.
- [ ] No trailing newline unless the statement shows one.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Quoting](https://www.gnu.org/software/bash/manual/html_node/Quoting.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/strange-files); original Git blob `593fdd07f17c5253b4798895f27833268efb984e`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
