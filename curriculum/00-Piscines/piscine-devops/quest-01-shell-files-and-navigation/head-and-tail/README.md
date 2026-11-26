## head-and-tail

### Instructions

Create the script `head-and-tail.sh` which will show the first and last lines of the file `HeadTail.txt`

- Where to look : https://((DOMAIN))/assets/devops-branch/HeadTail.txt

- What to use : `curl` and `head` and `tail`

- The output should be exactly like the example below but with the expected name

```console
$ ./head-and-tail.sh | cat -e
Hello My username is: <...>,$
so my passwd is: <...>$
$
```

### Hints

With `curl` you can get the content of the file from the url:

```console
$ curl https://((DOMAIN))/assets/devops-branch/HeadTail.txt
<...>
$
```

`head` print the top N number of data of the given input. By default, it prints the first 10 lines of the specified files:

```console
$head file
<first 10 lines>
$head -1 file
<first 1 line>
$
```

`tail` print the last N number of data of the given input. By default, it prints the last 10 lines of the specified files:

```console
$ tail file
<last 10 lines>
$ tail -1 file
<last 1 line>
$
```

You may need to use pipes `(|)` and the logical operator `&&`.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`skip-lines`](../skip-lines/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Downloading with `curl` and using `head`/`tail`.

### Implementation milestones

1. Fetch the file with `curl -s`.
2. Print its first and last lines.

### Independent test matrix

- [ ] Compare your output with the statement using `| cat -e` so stray spaces and missing newlines show up.

### Original audit and source boundaries

**Note:** The statement points at a campus `((DOMAIN))` host; outside 01Edu, recreate the referenced file locally and note the substitution.

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [curl man page](https://curl.se/docs/manpage.html)
- [coreutils — head](https://www.gnu.org/software/coreutils/manual/html_node/head-invocation.html)
- [coreutils — tail](https://www.gnu.org/software/coreutils/manual/html_node/tail-invocation.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/head-and-tail); original Git blob `57ebca884224ee31b8e0d5ce7865de326093d15a`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
