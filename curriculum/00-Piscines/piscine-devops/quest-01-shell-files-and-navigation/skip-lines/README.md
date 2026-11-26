## Skip lines

### Instructions

Write a command line in a `skip-lines.sh` file that prints the result of a `ls -l` skipping every even line, starting with the **first** one.

Example:

```console
$ ls -l
drwxr-xr-x 16 User User      4096 nov 11 10:55 Desktop
drwxr-xr-x 22 User User      4096 nov  4 10:02 Documents
drwxr-xr-x  6 User User      4096 nov 11 10:40 Downloads
drwxr-xr-x  2 User User      4096 mar 31  2022 Music
drwxr-xr-x  2 User User      4096 set 29 10:34 Pictures
drwxr-xr-x  2 User User      4096 nov 23  2021 Public
```

What we want your script to do is:

```console
drwxr-xr-x 16 User User      4096 nov 11 10:55 Desktop
drwxr-xr-x  6 User User      4096 nov 11 10:40 Downloads
drwxr-xr-x  2 User User      4096 set 29 10:34 Pictures
```

### Hints

Here are some Commands that can help you:

- `sed`. Edit text in a scriptable manner.
  - Print just a first line to stdout:
    `{{command}} | sed -n '1p'`

```console
$ cat file
AIX
Solaris
Unix
Linux
HPUX
$ sed -n '1p' file
AIX
```

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!

### References

- [Sed](https://www.gnu.org/software/sed/manual/sed.html).


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`left`](../left/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Selecting alternate lines with `sed` or `awk`.

### Implementation milestones

1. Pipe `ls -l` into a filter that keeps lines 1, 3, 5…

### Independent test matrix

- [ ] Works for any listing length.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [GNU sed manual](https://www.gnu.org/software/sed/manual/sed.html)
- [GNU awk manual](https://www.gnu.org/software/gawk/manual/gawk.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/skip-lines); original Git blob `fb01fbff686af04e6fef95fe02a6adbdafb41da4`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
