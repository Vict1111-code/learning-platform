## Insertion Sort Analyzer

### Instructions

Write a function `insertionSortAnalyzer(arr, comparator)` that:

- Takes an array `arr` and a comparator function `comparator`.
- Sorts the array using the **insertion sort** algorithm and returns an object with the following properties:
  - `sortedArray`: The sorted array.
  - `iterations`: The total number of iterations (steps) performed during the sort.
  - `swaps`: The total number of swaps performed during the sort.

### Expected function

```js
function insertionSortAnalyzer(arr, comparator) {}
```

### Usage

Here is a possible program to test your function:

```js
const comparator = (a, b) => a - b;

const result = insertionSortAnalyzer([5, 2, 4, 6, 1, 3], comparator);

console.log(result);
```

And its output:

```console
$ node main.js
{
  sortedArray: [1, 2, 3, 4, 5, 6],
  iterations: 15,
  swaps: 8
}
$
```

### Notes

- The `comparator` function determines the sorting order:
  - If `comparator(a, b)` returns a value < 0, `a` is considered smaller than `b`.
  - If it returns 0, `a` and `b` are considered equal.
  - If it returns a value > 0, `a` is considered greater than `b`.
- You should implement a **step-by-step insertion sort**, counting both the number of iterations through the array and the number of swaps performed.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Complete JavaScript arrays, nested iteration, functions and conditionals. For sorting analyzers, review comparator callbacks, stable sorting properties and loop iteration counts.

## Skills, Tech Stack & Concepts

JavaScript, arrays, loops, functions, pure input/output contracts, algorithm analysis, test-driven validation and comparator-based algorithms. **Focus:** Insertion sort with comparator callback and exact iteration/swap accounting; do not replace with built-in sort.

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

[Official original](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/js-insertion-sort-analyzer/README.md); original Git blob `39986a54b9d5e3082ab9d75741cf78eddf1c0421`. Content preceding the divider is original, unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
