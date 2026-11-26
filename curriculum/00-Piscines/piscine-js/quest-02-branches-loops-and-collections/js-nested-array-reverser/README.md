## Nested Array Reverser

### Instructions

Write a function `nestedArrayReverser(words)` that takes a 2D array of `words`, reverses the order of the inner arrays, reverses the order of words within each inner array, and returns a single string with all the words joined by a space.

### Expected function

```javascript
nestedArrayReverser(words);
```

### Usage

Here is a possible program to test your function:

```javascript
console.log(
  nestedArrayReverser([
    ["hello", "world"],
    ["this", "is"],
    ["a", "test"],
  ]),
  console.log(nestedArrayReverser([])),
);
```

And its output:

```console
$ node main.js
test a is this world hello
$
$
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Complete JavaScript arrays, nested iteration, functions and conditionals. For sorting analyzers, review comparator callbacks, stable sorting properties and loop iteration counts.

## Skills, Tech Stack & Concepts

JavaScript, arrays, loops, functions, pure input/output contracts, algorithm analysis, test-driven validation and comparator-based algorithms. **Focus:** Nested array order, inner-array order and string joining; preserve output shape and handling of [].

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

[Official original](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/js-nested-array-reverser/README.md); original Git blob `24ed0888817fdbb39da5bd0ccbea6563ab2442c3`. Content preceding the divider is original, unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
