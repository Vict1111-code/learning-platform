## push-swap

### Objectives

Push-Swap is a very simple project that uses a Non-Comparative Sorting Algorithm. You have at your disposal a list of `int` values, two stacks (`a` and `b`) and a set of instructions.

You will have to write 2 programs:

- **push-swap**, which calculates and displays on the standard output the smallest program using push-swap instruction language that sorts integer arguments received.
- **checker**, which takes integer arguments and reads instructions on the standard input. Once read, checker executes them and displays `OK` if integers are sorted. Otherwise, it will display `KO`.

As said before, you will have two stacks at your disposal. Your goal is to sort the stack `a`, that will contain the `int` values received, in ascending order, using both stacks and a set of instructions.

These are the instructions that you can use to sort the stack :

- `pa` push the top first element of stack `b` to stack `a`
- `pb` push the top first element of stack `a` to stack `b`
- `sa` swap first 2 elements of stack `a`
- `sb` swap first 2 elements of stack `b`
- `ss` execute `sa` and `sb`
- `ra` rotate stack `a` (shift up all elements of stack `a` by 1, the first element becomes the last one)
- `rb` rotate stack `b`
- `rr` execute `ra` and `rb`
- `rra` reverse rotate `a` (shift down all elements of stack `a` by 1, the last element becomes the first one)
- `rrb` reverse rotate `b`
- `rrr` execute `rra` and `rrb`

#### Example

```console
Init a and b :
2
1
3
6
8
5
= =
a b
---------------------------------------
Exec sa :
1
2
3
6
8
5
= =
a b
---------------------------------------
Exec pb pb pb :
6 3
8 2
5 1
= =
a b
---------------------------------------
Exec rb :
6 2
8 1
5 3
= =
a b
---------------------------------------
Exec rra and rrb (equivalent to rrr):
5 3
6 2
8 1
= =
a b
---------------------------------------
Exec pa pa pa:
1
2
3
5
6
8
= =
a b
```

#### The push-swap program

- You have to write a program named push-swap, which will receive as an argument the stack `a` formatted as a list of integers. The first integer should be at the top of the stack.
- The program must display the smallest list of instructions possible to sort the stack `a`, with the smallest number being at the top.
- Instructions must be separated by a `\n` and nothing else.
- The goal is to sort the stack with the minimum possible number of operations.
- In case of error, you must display `Error` followed by a `\n` on the standard error. Errors are understood as: some arguments are not integers and/or there are duplicates.
- If there are no arguments, the program does not display anything (0 instructions).

```console
$ ./push-swap "2 1 3 6 5 8"
pb
pb
ra
sa
rrr
pa
pa
$ ./push-swap "0 one 2 3"
Error
$ ./push-swap
$
```

#### The checker program

- You have to write a program named checker, which will get as an argument the stack `a` formatted as a list of integers. The first argument should be at the top of the stack (be careful about the order). If no argument is given, checker stops and displays nothing.
- Checker will then read instructions on the standard input, each instruction will be followed by `\n`. Once all the instructions have been read, checker will execute them on the stack received as an argument.
- If after executing those instructions, stack `a` is actually sorted and `b` is empty, then checker must display "OK" followed by a `\n` on the standard output. In every other case, checker must display "KO" followed by a `\n` on the standard output.
- In case of error, you must display Error followed by a `\n` on the standard error. Errors include for example: some arguments are not integers, there are duplicates, an instruction do not exist and/or is incorrectly formatted.
- In case of there are no arguments, the program displays nothing.

```console
$ ./checker "3 2 1 0"
sa
rra
pb
KO
$ echo -e "rra\npb\nsa\n" | ./checker "3 2 one 0"
Error
$ echo -e "rra\npb\nsa\nrra\npa"
rra
pb
sa
rra
pa
$ echo -e "rra\npb\nsa\nrra\npa" | ./checker "3 2 1 0"
OK
$ ./checker
$
```

### Instructions

- Your project must be written in **Go**.
- The code must respect the [**good practices**](../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).
- The first executable file must be named **checker** and the second **push-swap**.
- You have to be able to handle the errors.

### Allowed packages

- Only the [standard Go](https://golang.org/pkg/) packages are allowed

### Usage

```console
$ ARG="4 67 3 87 23"; ./push-swap "$ARG" | wc -l
6
$ ARG="4 67 3 87 23"; ./push-swap "$ARG" | ./checker "$ARG"
OK
$
```

If the program checker displays KO, it means that your **push-swap** came up with a list of instructions that does not sort the list.

This project will help you learn about :

- the use of basic algorithms
- the use of sorting algorithms
- the use of stacks

### Help
https://en.wikipedia.org/wiki/Sorting_algorithm

---

## Reconstruction learning guide

> Editorial teaching and audit supplement only. The original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide is not a reference implementation or substitute assessment.

### Prerequisites

Imperative programming, integer parsing, arrays or linked lists, stack operations, algorithm complexity, sorting, standard input and standard error. Understand how to build two command-line programs with shared stack logic.

### Skills, Tech Stack & Concepts

- **Deliverables:** Two executables, `push-swap` (emits newline-delimited stack operations) and `checker` (reads operations from stdin and prints `OK` or `KO`).
- **Operations:** Exactly `pa`, `pb`, `sa`, `sb`, `ss`, `ra`, `rb`, `rr`, `rra`, `rrb`, `rrr`. Top of stack `a` is the first input integer. The sort order is ascending with the smallest on top.
- **Optimization:** Minimize emitted instructions, especially short inputs; consider cost models and ranks/coordinate compression while preserving actual integer values.
- **Original audit's Go rule:** Only standard packages, `Error\n` on **stderr** for invalid integers/duplicates; **no output** if no arguments or already sorted.

### Suggested implementation milestones

1. Build a shared argument parser with duplicate detection and explicit error output; test no-argument and already-sorted cases.
2. Implement all eleven stack instructions as pure, independently tested state transitions; define behavior for empty/singleton stacks.
3. Build `checker`: parse stdin operation lines, reject unknown commands, execute against initial `a`, and require `a` sorted **and `b` empty** to return `OK`.
4. Implement `push-swap` for very small lists first, then scale with a provably sorting strategy and bounded instruction counts.
5. Fuzz-check `./push-swap "$ARG" | ./checker "$ARG"` on permutations, negatives and random sets. Compare 5-element command counts against the original audit.
6. Run the [official audit](./audit/README.md), recording whether the 100-element performance rubric (under 700 instructions) is achieved; distinguish bonus metrics from core validity.

### Independent test matrix

- [ ] No arguments or already sorted input generates **zero instructions**.
- [ ] Nonintegers and duplicate values print exactly `Error\n` to stderr.
- [ ] Test all stack operations with empty, one-element and multi-element inputs; combined double actions apply to both stacks.
- [ ] `checker` returns `KO` for the original invalid sequence and `OK` for its valid sequence; student-generated instructions yield `OK`.
- [ ] Original audit: `2 1 3 6 5 8` sorts with **fewer than nine** instructions; random 5-element cases use **fewer than twelve**.
- [ ] The 100-element under-700-operations comparison is marked a **general/bonus** audit objective rather than an unqualified universal pass requirement.
- [ ] Output consists solely of valid instructions, one per line.

### Source and dependency caveats

The subject calls its approach “non-comparative sorting,” but the actual assignment is to sort through a constrained instruction language; many valid strategies evaluate values while selecting moves. Do not interpret the label as a strict prohibition on comparisons. The auditor lists Go standard-package restrictions; retain the official wording and check the source before choosing dependencies. The `checker` must assess full final stack state, not merely monotonic order of `a`.

### Learning Resources

- [Stack data structure](https://en.wikipedia.org/wiki/Stack_(abstract_data_type))
- [Sorting algorithms](https://en.wikipedia.org/wiki/Sorting_algorithm)
- [Go standard packages](https://pkg.go.dev/std)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Inner Ring Imperative Algorithm projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
