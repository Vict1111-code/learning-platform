## division

### Instructions

In this exercise, you will make a script `division.sh` that will take two arguments from the command line, and divide the first one by the second one.

The division should return only the integer quotient (whole number part), ignoring any decimal remainder.

You will need to handle what to do when the inputs are wrong:

- If the divisor is `0` you will need to output `Error: division by zero is not allowed`.
- If the arguments are not integers, the output should be `Error: both arguments must be integers`.
- In the case where the number of arguments are not enough, the output should be `Error: two numbers must be provided`.

Your script should handle very large integers as well.
For this exercise the use of the `test` command is not allowed.

### Usage

```console
$ ./divide.sh 4 1
4
$ ./divide.sh 7 3
2
$ ./divide.sh 100 7
14
$
```

### Hints

You can use the following to help you solve this exercise:

[Bash conditional construct](https://www.gnu.org/software/bash/manual/bash.html#Conditional-Constructs) can be used to decide whether to execute a specific command. Below an example `script.sh`.

```bash
#!/usr/bin/env bash
if [[ 1 > 2 ]]; then
echo "true"
else
echo "false"
fi
```

And its output:

```console
$ bash script.sh
false
```

It is possible to combine several conditions with the **AND** (`&&`) and **OR** (`||`) logical operators. Below and example `script.sh`.

```bash
if [[ 1 > 2 ]] || [[ 1 == 1 ]]; then
echo "true"
else
echo "false"
fi
if [[ 1 > 2 ]] && [[ 1 == 1 ]]; then
echo "true"
else
echo "false"
fi
```

And its output:

```console
true
false
```

[bc](https://www.gnu.org/software/bc/manual/html_mono/bc.html) is a Unix utility that performs arbitrary precision arithmetic. It is particularly useful to handle numbers that are too large. One way of using it is as below:

```console
$ echo "2 + 2" | bc
4
$
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`plus`](../plus/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Integer division, input validation with regex, very large integers, no `test` command.

### Implementation milestones

1. Check argument count, integer format and zero divisor with `[[ ]]` and `=~`.
2. Use a tool that handles big integers (e.g. `bc` or `expr`).

### Independent test matrix

- [ ] Each error message matches exactly.
- [ ] Very large integers still divide correctly.

### Original audit and source boundaries

**Note:** The statement asks for `division.sh` but its usage example runs `./divide.sh`; submit the file name your checker expects (the statement's instruction names `division.sh`).

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html)
- [Bash — Shell arithmetic](https://www.gnu.org/software/bash/manual/html_node/Shell-Arithmetic.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/division); original Git blob `699f31ee31fea67da77f43d02346841b5f00d14f`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
