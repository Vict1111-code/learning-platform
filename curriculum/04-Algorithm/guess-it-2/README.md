## guess-it-2

### Objectives

Now that you have even more statistical knowledge, you will guess even more numbers. This time it will be a bit harder.

### Instructions

That is right, you must build a program that given a number as standard input, prints out a range in which the next number provided should be. Just like last time.

The data received by the program, as always, will be presented as below:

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

Each of the numbers will be your standard input and the purpose of your program is for you to find the range in which the next number will be in.
This range should have a space separating the lower limit from the upper one like in the example:

```console
>$ ./your_program
189      --> standard input
120 200  --> range for the next input, in this case for the number 113
113      --> standard input
160 230  --> range for the next input, in this case for the number 121
121      --> standard input
110 140  --> range for the next input, in this case for the number 114
114      --> standard input
100 200  --> range for the next input, in this case for the number 145
145      --> standard input
1 99     --> range for the next input, in this case for the number 110
110      --> standard input
100 150  --> range for the next input, in this case for the number 145
145      --> standard input
...
```

As you can see, some of the ranges are not correct and some are bigger than others. This is just an example. If you wish, you can give a specific range in your program, that is fully up to you to decide. The intent of this exercise is for you to use the calculations you did in the previous exercise (`linear_stats`) to guess the numbers.

### Testing

Your program will be extensively tested, so performance should be prioritized. Testing will work as follow:

If you correctly guess the range for the next given number, your score will be incremented based on the size of your range. In other words, the bigger your range is, the smaller your score will be. So we advise you to find the perfect balance between a small range and a good guess.

In order for auditors to test your program, you will have to follow the next steps:

- create a folder called **`student`**
- copy the files that are needed to run your program into this folder
- write an **executable** shell script named `script.sh` containing the command(s) to run your program, **from the root folder of the provided tester** (see below where to find it)

Here is a following example of the script, assuming that the program is called `solution` and was written in JS(Javascript):

```sh
#!/bin/sh
# We assume that we are on the root folder, so we have to enter the
# student folder in order to run the `solution.js` file
node ./student/solution.js
```

You can choose one of the following languages to build your program: Golang, JS, rust, python.

If you fail one of these steps, the test will not work. So we advise you to run the test by downloading [this zip file](https://assets.01-edu.org/guess-it/guess-it-dockerized.zip) containing the tester. You should place the `student/` folder in the root directory of the items provided and read its instructions. The data sets used to test this exercise will be `Data 4` and `Data 5`.

This project will help you learn about:

- Statistical and Probabilities Calculations
- Scripting

---

## Reconstruction learning guide

> Editorial learning supplement. The official source instructions and [original peer audit](./audit/README.md) remain unchanged; the following is not an implementation or alternative grading contract.

### Prerequisites

Complete [Linear Stats](../linear-stats/README.md) and preferably [Guess It 1](../guess-it-1/README.md). Understand least-squares linear regression, Pearson correlation, incremental statistics, stdin processing, and prediction intervals.

### Skills, Tech Stack & Concepts

- **Permitted languages:** Go, JavaScript, Rust or Python.
- **Streaming I/O:** One new observed value per stdin line and one whitespace-separated `lower upper` range for the following value.
- **Advanced forecasting:** Trend estimation, residual error, drift, interval-width/coverage trade-offs, correlation, model comparison and bounded-time computation.
- **Testing:** Original ZIP-based tester, **Data 4 and Data 5** and baseline opponents specific to the second challenge.

### Suggested implementation milestones

1. Reuse the tester-compatible `student/` plus executable `script.sh` contract from Guess It 1.
2. Model the observations as `(line_index, value)`; incorporate regression/trend information from Linear Stats while responding promptly to each line.
3. Build a coherent, valid next-value interval and examine performance on trending, noisy, constant and abrupt-change sequences; do not assume a particular hidden dataset distribution.
4. Compare to the supplied `big-range`, `linear-regr` and `correlation-coef` opponents on **Data 4 and Data 5**, running each comparator/dataset pair three times.
5. Follow [the official audit](./audit/README.md). Treat `mse` and `nic` as **bonus**, not mandatory comparisons.

### Independent test matrix

- [ ] Program emits a well-formed `lower upper` range after each input without prompts, labels or debug output.
- [ ] Executable `student/script.sh` runs from tester root and uses an allowed implementation language.
- [ ] Trends are computed using the **zero-based x-coordinate interpretation** from Linear Stats, not by treating input values as x.
- [ ] Against **big-range**, **linear-regr** and **correlation-coef**, score at least two wins in three runs for **each** of Data 4 and Data 5.
- [ ] Additional `mse` and `nic` opponent victories are bonus-only; long sequences remain performant.

### Source and dependency caveats

The original describes Linear Stats as `linear_stats`, whereas the catalog folder is `linear-stats`. This is a naming variation, not a separate missing subject. Guess It 2 uses **Data 4 and 5**, not Data 1–3. Competitor performance is score-based and stochastic enough that a single test run is not sufficient for the source's three-repeat audit.

### Learning Resources

- [Linear regression](https://en.wikipedia.org/wiki/Linear_regression)
- [Pearson correlation](https://en.wikipedia.org/wiki/Pearson_correlation_coefficient)
- [Prediction interval](https://en.wikipedia.org/wiki/Prediction_interval)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Algorithm projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
