## crossword

### Instructions

Create the function `crosswordSolver` that is able to solve an empty crossword puzzle. The function must be submitted in a file named `crosswordSolver.js`.

The function takes two arguments:

1. an empty puzzle, passed as a string and
2. a list of words to fill in the puzzle (no double words allowed)

The function must print on the console a string representing the puzzle filled with the input words.

The empty puzzle will be a string with the following rules:

- each character will be either a number, a `.` or a `\n`;
- a number represents the number of words starting from the specific position and a `.` represents a space that does not need to be filled.

If the puzzle or list of words provided as inputs does not guarantee a unique solution, or any other conditions stated above are not met, the function must print `'Error'`.

### Examples

```js
const emptyPuzzle = `2001
0..0
1000
0..0`
const words = ['casa', 'alan', 'ciao', 'anta']

crosswordSolver(emptyPuzzle, words)

/* output:
`casa
i..l
anta
o..n`
*/
```

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

JS Piscine Quests 02–04 and 08: strings, arrays, recursion and input validation.

### Skills, Tech Stack & Concepts

Parsing a grid from a string, deriving word slots (the number in a cell counts words starting there, horizontal and vertical), constraint satisfaction with backtracking, uniqueness checking, strict input validation (`Error` for invalid input, duplicate words or non-unique solutions), function file contract (`crosswordSolver.js`).

### Suggested implementation milestones

1. Validate inputs: puzzle string only digits, `.` and `\n`; words array of unique strings.
2. Build the grid and extract every slot with start position, direction and length; check the start counts match the digits.
3. Check slot count equals word count.
4. Backtrack to place words, respecting crossings.
5. Count solutions; print the grid only if exactly one exists, else `Error`.

### Independent test matrix

- [ ] The statement example prints the exact filled grid.
- [ ] Duplicate words → `Error`.
- [ ] Wrong number of words, impossible fit, or invalid characters → `Error`.
- [ ] Puzzles with two valid fillings → `Error`.
- [ ] Larger puzzles from the audit finish within the time frame in the good practices.

### Source and dependency caveats

The audit refers to the shared [good practices](../good-practices/README.md) document; an exact copy of the official file is kept beside the raids so the original relative link resolves.

### Learning Resources

- [Backtracking (Wikipedia)](https://en.wikipedia.org/wiki/Backtracking)
- [MDN — `String.prototype.split()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/split)
- [Original audit](./audit/README.md)
