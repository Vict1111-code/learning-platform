## linear-stats

This time, like in the first exercise, you will have to build a program that prints various statistical calculations. Now, you will focus on the `Linear Regression Line` and the `Pearson Correlation Coefficent`.

### Instructions

Your program must be able to read from a file and print the result of each statistic mentioned above. In other words, your program must be able to read the data present in the path passed as argument. The data in the file will be presented as below:

```console
189
113
121
114
145
110
...
```

This data represents a graph in which the values of the x axis are the number of the lines (0, 1, 2, 3, 4, 5 ...) and the values of the y axis are the actual numbers (189, 113, 121, 114, 145, 110...).

To run your program, a command similar to this one will be used if your project is made in Go:

```sh
>$ go run your-program.go data.txt
```

After reading the file, your program should print the `Linear Regression Line` and the `Pearson Correlation Coefficient` in the following format:

```console
Linear Regression Line: y = <value>x + <value>
Pearson Correlation Coefficient: <value>
```

The values in between the single angle quotation marks (`< >`) should be a decimal number. The values for the `Linear Regression Line` should have 6 decimal places, while the `Pearson Correlation Coefficient` value should have 10 decimal places.

#### Testing

Your program will be tested by an auditor who will run a program provided by us, that creates a random data set of numbers and prints the result. The auditor task is to compare how your program performed.

You can choose the language in which you want to build your program.

This program will help you learn about:

- Statistical and Probabilities Calculations
  - [Linear Regression Line](https://en.wikipedia.org/wiki/Linear_regression)
  - [Pearson Correlation Coefficient](https://en.wikipedia.org/wiki/Pearson_correlation_coefficient)

---

## Reconstruction learning guide

> Editorial learning supplement. The official source instructions and [original peer audit](./audit/README.md) remain unchanged; the following is not an implementation or alternative grading contract.

### Prerequisites

[Math Skills](../math-skills/README.md), numeric file input, means/variance, algebra, the Cartesian coordinate system and floating-point precision. The original introduces this project as the follow-up to “the first exercise.”

### Skills, Tech Stack & Concepts

- **Language:** Any programming language is permitted.
- **Statistics:** Ordinary least-squares **linear regression** and Pearson correlation, the distinction between regression slope/intercept and unitless correlation, data indexing, covariance and zero-variance handling.
- **Exact output contract:** `Linear Regression Line: y = <value>x + <value>` with slope/intercept at **six decimal places**; `Pearson Correlation Coefficient: <value>` at **ten decimal places**.
- **Data interpretation:** Each input line is a Y-value; X is its **zero-based line index** (`0, 1, 2, ...`).

### Suggested implementation milestones

1. Parse the input file specified as the program's CLI argument, mapping the first measurement to `x=0` and the next to `x=1`.
2. Calculate means, centered sums, least-squares slope/intercept and Pearson coefficient, retaining floating-point precision until final formatting.
3. Render the exact labels, signed values and fixed six-/ten-decimal output formats. Pay attention to the subject's literal ` + ` between terms even when the intercept is negative.
4. Test linearly increasing, decreasing, constant-Y, irregular, small and large datasets; handle undefined correlation cases deliberately.
5. Compare generated results with the official `./bin/linear-stats` evaluator on at least four independent datasets following the [original audit](./audit/README.md).

### Independent test matrix

- [ ] X values correspond to line numbers beginning at zero, not the input numeric values themselves.
- [ ] Slope/intercept are printed with six decimals; correlation with ten, preserving correct signs and precision.
- [ ] Perfect positive/negative trends approach coefficients `+1` and `-1`; constant responses and too-few-points datasets do not cause unexpected crashes.
- [ ] Output labels and format match exactly; official tester results match on initial and three additional datasets.
- [ ] A new dataset is processed afresh without leaking values from previous runs.

### Source and dependency caveats

The original calls the dependent previous exercise “the first exercise,” while Guess It 2 names `linear_stats` with an underscore; the catalog folder is [`linear-stats`](./README.md). The one-line format's literal `x +` is part of the stated output, so do not silently rewrite it to the conventional subtraction notation. Correlation on zero-variance input is mathematically undefined; the original gives no required error text. Use the supplied tester to resolve edge cases.

### Learning Resources

- [Linear regression](https://en.wikipedia.org/wiki/Linear_regression)
- [Pearson correlation](https://en.wikipedia.org/wiki/Pearson_correlation_coefficient)
- [Numerical stability](https://en.wikipedia.org/wiki/Numerical_stability)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Algorithm projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
