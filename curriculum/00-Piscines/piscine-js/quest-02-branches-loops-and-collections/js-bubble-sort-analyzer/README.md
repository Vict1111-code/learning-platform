## Bubble Sort Analyzer

### Instructions

Write a function `bubbleSortAnalyzer(arr, comparator)` that:

- Takes an array `arr` and a comparator function `comparator`.
- Sorts the array using the **bubble sort** algorithm and returns an object with the following properties:
  - `sortedArray`: The sorted array.
  - `iterations`: The total number of iterations (steps) performed during the sort.
  - `swaps`: The total number of swaps performed during the sort.

### Expected function

```js
function bubbleSortAnalyzer(arr, comparator) {}
```

### Usage

Here is a possible program to test your function:

```js
const comparator = (a, b) => a - b;

const result = bubbleSortAnalyzer([4, 2, 7, 1, 3], comparator);

console.log(result);
```

And its output:

```console
$ node main.js
{
  sortedArray: [1, 2, 3, 4, 7],
  iterations: 10,
  swaps: 7
}
$
```

### Notes

- The `comparator` function determines the sorting order:
  - If `comparator(a, b)` returns a value < 0, `a` is considered smaller than `b`.
  - If it returns 0, `a` and `b` are considered equal.
  - If it returns a value > 0, `a` is considered greater than `b`.
- You should implement a **step-by-step bubble sort**, counting both the number of iterations through the array and the number of swaps performed.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Complete JavaScript arrays, nested iteration, functions and conditionals. For sorting analyzers, review comparator callbacks, stable sorting properties and loop iteration counts.

## Skills, Tech Stack & Concepts

JavaScript, arrays, loops, functions, pure input/output contracts, algorithm analysis, test-driven validation and comparator-based algorithms. **Focus:** Bubble sort with comparator callback, iteration and swap counting; reproduce expected intermediate step semantics.

### Implementation milestones

1. Preserve the exact official input and output API.
2. Enumerate empty/singleton, ascending/descending, equal and duplicate inputs where relevant.
3. Implement the specified algorithm rather than substituting a different one.
4. Verify the original examples, particularly iteration and swap counts, and explain time/space complexity.

### Original audit and source boundaries

The pinned official subject directory contains only `README.md`, and no public peer-audit file. Do not infer hidden evaluation requirements or modify any original expected outputs.

## Learning Resources

- [MDN — Arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [MDN — Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)
- [Sorting algorithm](https://en.wikipedia.org/wiki/Sorting_algorithm)

### Official provenance

[Official original](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/js-bubble-sort-analyzer/README.md); original Git blob `c6a2c934cdb60e5df87e6d4689ecd55b210c0e3d`. Content preceding the divider is original, unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
