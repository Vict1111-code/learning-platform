## guess-it-1

### Objectives

Now that you have the math skills up and running, it is time for you to guess numbers. Find a way to implement the `math-skills` exercise into this one.

### Instructions

That is right, you must build a program that given a number as standard input, prints out a range in which the next number provided should be.

The data received by the program, as always, will be presented as the following example:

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
$ ./your_program
189 --> the standard input
120 200    --> the range for the next input, in this case for the number 113
113 --> the standard input
160 230    --> the range for the next input, in this case for the number 121
121 --> the standard input
110 140    --> the range for the next input, in this case for the number 114
114 --> the standard input
100 200    --> the range for the next input, in this case for the number 145
145 --> the standard input
1 99      --> the range for the next input, in this case for the number 110
110 --> the standard input
100 150    --> the range for the next input, in this case for the number
145
...
```

As seen above, some of the ranges are not correct and some are bigger than others. As this is just an example, if you so wish, a specific range in your program can be given. That is fully up to you to decide. The intent of this exercise is to use the calculations you did in the `math-skills` exercise to guess the numbers.

### Testing

Your program will be extensively tested, so performance should be prioritized. Testing will work as follow:

If you guess correctly the range for the next given number, your score will be incremented based on the size of your range. In other words, the bigger your range is, the smaller your score will be. So we advise you to find the perfect balance between a small range and a good guess.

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

You can choose one of the following languages to build your program: golang, JS, rust, python.

If you fail one of these steps, the test will not work. So we advise you to run the test by downloading [this zip file](https://assets.01-edu.org/guess-it/guess-it-dockerized.zip) containing the tester. You should place the `student/` folder in the root directory of the items provided and read its instructions. The data sets used to test this exercise will be `Data 1`, `Data 2` and `Data 3`.

This project will help you learn about:

- Statistical and Probabilities Calculation
- Scripting

---

## Reconstruction learning guide

> Editorial learning supplement. The official source instructions and [original peer audit](./audit/README.md) remain unchanged; the following is not an implementation or alternative grading contract.

### Prerequisites

Complete [Math Skills](../math-skills/README.md) or reproduce its statistical calculations: mean, median, variance and standard deviation. Understand stdin streaming, numerical range bounds, sequential data and competitive scoring.

### Skills, Tech Stack & Concepts

- **Permitted languages:** Go, JavaScript, Rust or Python (unlike the unrestricted language choice in the statistics subjects).
- **Streaming contract:** For **every newly read numeric line on stdin**, print a **lower and upper bound separated by a space** for the **next** value. Do not print explanations or debug text on stdout.
- **Statistical forecasting:** Sequential observations, outliers, range width, uncertainty, distribution changes and trade-offs between prediction coverage and interval tightness.
- **Tester packaging:** Supply a `student/` directory containing the program and an **executable `script.sh`** callable from the tester root.

### Suggested implementation milestones

1. Set up a streaming CLI entry point and tester-compatible `student/script.sh` invoking the chosen permitted language without assuming a different working directory.
2. Maintain statistics from observed values and define a prediction interval for the *next* incoming value; ensure each output has two valid numeric bounds in ascending order.
3. Test behavior with early samples, constant series, abrupt changes, spikes, negative values and long sequences without unnecessary repeated work.
4. Use the official `guess-it-dockerized.zip` tester on **Data 1, Data 2, Data 3**, comparing scores against the provided baseline programs.
5. Follow the [official peer audit](./audit/README.md), running each named dataset/opponent combination **three times** and recording at least **two wins out of three** where required.

### Independent test matrix

- [ ] Exactly one prediction range appears after each input measurement, formatted `lower upper` with a space and no commentary.
- [ ] Intervals are logically ordered, program stays alive for additional lines and handles end-of-input correctly.
- [ ] `student/script.sh` is executable, starts from the tester's **root**, and references the correct files in `student/`.
- [ ] Against **big-range**, **average**, and **median** baselines: test Data 1, 2 and 3, three repeats **per pairing**; target at least two wins per three runs.
- [ ] **nic** is a *bonus-only* opponent in the original audit, not a mandatory pass condition.

### Source and dependency caveats

The original example ranges are explicitly **illustrative, not correct predictions** and must not be hard-coded as expected outputs. The exercise is **scored for interval tightness when a true next value is included**, rather than requiring a single uniquely correct algorithm. Language availability is limited to Go/JS/Rust/Python here even though Math Skills permits any language. The external tester ZIP is referenced by the original but its binary availability must be validated independently.

### Learning Resources

- [Mean and variance](https://en.wikipedia.org/wiki/Variance)
- [Prediction interval](https://en.wikipedia.org/wiki/Prediction_interval)
- [Standard deviation](https://en.wikipedia.org/wiki/Standard_deviation)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Algorithm projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
