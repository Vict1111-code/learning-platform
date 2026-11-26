## Total

JS also provide another type of loop than the `while`

### for..of

`for..of` loops are used to iterate _over_ a value, for example you can iterate
over an array:

```js
let heroes = ['Superman', 'Batman', 'Onepuchman', 'Spiderman', 'Ultraman']

// ↙ the for of  ↙  keywords
for (let heroe of heroes) {
  // <- the value we iterate over
  //  ↖ variable declaration, will be each elements from the value
  // in this case, heroes, an array
  console.log(heroe)
}
```

From the value we have used so far, only `string` and `array` are iterable.

### Instructions

Declare the function `total` that compute the sum of all the values from the
given array

If the array is empty, `total` should return 0

**Example:**

```js
total([1, 1, 3]) // -> 5
total([6, 2, -3]) // -> 5
total([1, 2, 2]) // -> 5
total([0, -2]) // -> -2
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`diamon`](../diamon/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Accumulating a sum.

### Implementation milestones

1. Sum values; empty array returns 0.

### Independent test matrix

- [ ] Empty array.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/total); original Git blob `723704b6086cb149bd5e802e330d84abea9bbf90`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
