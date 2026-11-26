## set-internal-vars

### Instructions

Create a script `set-internal-vars.sh`, which will allow you to create and print the following variables.

- `MY_MESSAGE` which contains the string `"Hello World"`.
- `MY_NUM` which contains the number `100`.
- `MY_PI` which contains the number `3.142`.
- `MY_ARR` which contains `(one two three four five)`

Expected output:

```console
$ ./set-internal-vars.sh
Hello World
100
3.142
one, two, three, four, five
$
```

### Hints

Creating variables:

Variables can be created either at the shell or in shell-scripts. Any variable created within a shell script is lost when the script stops executing. A variable created at the prompt, however, will remain in existence until the shell is terminated. The syntax for creating a variable is :

`<variable name>=<value>`

If we type the `set` command without any additional parameters, we will get a list of all shell variables, environmental variables, local variables, and shell functions.

Use the `unset` command to remove a variable from your shell environment.

```console
$ MyVar=8472
$ echo $MyVar
8472
$ unset MyVar
$ echo $MyVar

$
```

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`set-env-vars`](../set-env-vars/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Shell variables versus environment variables; arrays.

### Implementation milestones

1. Declare the variables and array without exporting.
2. Print the array joined with `, `.

### Independent test matrix

- [ ] Output lines match exactly.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Arrays](https://www.gnu.org/software/bash/manual/html_node/Arrays.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/set-internal-vars); original Git blob `1c65fc05121323860fb10969bfd9383c724ce843`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
