## math-skills

### Objectives

The purpose of this project is for you to calculate the following:

- Average
- Median
- Variance
- Standard Deviation

### Instructions

Your program must be able to read from a file and print the result of each statistic mentioned above. In other words, your program must be able to read the data present in the path passed as argument. The data in the file will be presented as the following example:

```console
189
113
121
114
145
110
...
```

This data represents a [statistical population](https://en.wikipedia.org/wiki/Statistical_population): each line contains one value.

To run your program a command similar to this one will be used if your project is made in Go:

```sh
$> go run your-program.go data.txt
```

After reading the file, your program must execute each of the calculations asked above and print the results in the following manner (the following numbers are only examples):

```console
Average: 35
Median: 4
Variance: 5
Standard Deviation: 65
```

Please note that the values are rounded integers.

### Testing

Your program will be tested by an auditor who will run a program provided by us. This program creates a random data set of numbers and prints the result. The auditor job is to compare how your program performed.

You can choose the language in which you want to build your program.

This project will help you learn about:

- Statistics and Mathematics
  - [Average](https://en.wikipedia.org/wiki/Average)
  - [Median](https://en.wikipedia.org/wiki/Median)
  - [Variance](https://en.wikipedia.org/wiki/Variance)
  - [Standard Deviation](https://en.wikipedia.org/wiki/Standard_deviation)

---

## Reconstruction learning guide

> Editorial learning supplement. The official source instructions and [original peer audit](./audit/README.md) remain unchanged; the following is not an implementation or alternative grading contract.

### Prerequisites

File input and command-line arguments in a language of your choice, numeric parsing, sorting, elementary arithmetic, functions and handling invalid input. This project is the foundational statistics prerequisite named by [Guess It 1](../guess-it-1/README.md).

### Skills, Tech Stack & Concepts

- **Language:** Source permits any programming language; Go is an example rather than a requirement.
- **Statistics:** Arithmetic mean, median (including even-length inputs), **population** variance and population standard deviation, sorting, numerical precision and rounded integer output.
- **I/O contract:** Read a path argument, parse one numeric value per line, print exactly four labeled values: `Average`, `Median`, `Variance`, and `Standard Deviation`.

### Suggested implementation milestones

1. Accept a file path from the command line, read one value per line and handle missing files and malformed input without accidental debug output.
2. Implement mean, median, variance and standard deviation as independently testable functions. Choose the **population denominator** as indicated by the source's “statistical population” description.
3. Round final outputs to integers, keeping enough floating-point precision during intermediate calculations. Check expected rounding conventions against the official tester for half-way cases.
4. Render all four output lines in the original label order and formatting; compare with the official `math-skills` reference executable on multiple generated datasets.
5. Complete the [original audit](./audit/README.md), which compares four total executions (initial plus three repeats).

### Independent test matrix

- [ ] One-element, odd-count, even-count, identical-value, negative and fractional datasets produce valid statistical results.
- [ ] Median is correctly computed after sorting; variance uses all values and the selected population convention.
- [ ] All four output values are **rounded integers**, not fixed-decimal strings; labels and their order match the subject.
- [ ] Compare to the provided `./bin/math-skills` or `./run.sh math-skills` tester across at least four datasets.
- [ ] Test empty/malformed files, large magnitudes and precision as defensive engineering cases, while keeping the official display contract.

### Source and dependency caveats

The source says the data represent a **statistical population** and prints rounded integers, but does not specify every rounding tie convention. Do not assume Python `round()`, Go `math.Round()` or integer truncation necessarily matches the official tester at a half-way boundary. The official archive at `assets.01-edu.org/stats-projects/stat-bin-dockerized.zip` is shared with Linear Stats; availability and its contents must be checked separately.

### Learning Resources

- [Statistics: population](https://en.wikipedia.org/wiki/Statistical_population)
- [Mean](https://en.wikipedia.org/wiki/Arithmetic_mean)
- [Median](https://en.wikipedia.org/wiki/Median)
- [Variance](https://en.wikipedia.org/wiki/Variance)
- [Standard deviation](https://en.wikipedia.org/wiki/Standard_deviation)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Algorithm projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
