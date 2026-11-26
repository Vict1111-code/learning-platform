## FikBuk

### Instructions

Create a `fikBuk` function that takes a number `n` and will start counting from
`1` to `n`.

You will return an array from those values

for each numbers in between `1` and `n` you must do the following:

- if the number is a multiple of `3` add `Fik` to the array
- if the number is a multiple of `5` add `Buk` to the array
- if the number is a multiple of both `3` and `5` add `FikBuk` to the array
- otherwise add the number to the array

**Example:**

```js
fikBuk(3) // -> [1, 2, 'Fik']
fikBuk(5) // -> [1, 2, 'Fik', 4, 'Buk']
fikBuk(16) // -> [...7, 8, 'Fik', 'Buk', 11, 'Fik', 13, 14, 'FikBuk', 16]
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`power-ranger`](../power-ranger/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** FizzBuzz-style conditions in a loop.

### Implementation milestones

1. Build the array with `Fik`, `Buk`, `FikBuk` or the number.

### Independent test matrix

- [ ] 15 → `FikBuk`.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Remainder (%)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Remainder)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/fikbuk); original Git blob `39c7d8271b727c4d70078f1940250f2e5b6df692`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
