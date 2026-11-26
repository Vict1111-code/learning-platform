## Names plz

### Chaining methods

One common pattern in javascript is to chain methods to achieve a specific goal:

```js
let title = 'Title:   THE MATRIX  '
  .slice(6) //          '   THE MATRIX  '
  .trim() //            'THE MATRIX'
  .toLowerCase() //     'the matrix'
  .replace(' ', '-') // 'the-matrix'

// Final result:
console.log(title) // 'the-matrix'
```

This is an example of a chaining 4 different methods to transform the original
string `'Title: THE MATRIX '` into `'the-matrix'`.

### Instructions

It's now your turn to chain methods!

Declare a `namePlz` function that takes an array of objects with a `.name`
string property and does:

- `.map` form objects to get only the property `name`
- `.join` each names with a `,` and a space

**Example:**

```js
const result = namePlz([
  { name: 'Wasan' },
  { name: 'Alanoud' },
  { name: 'Salama' },
  { name: 'Yousuf' },
  { name: 'Maitha' },
])

console.log(result) // 'Wasan, Alanoud, Salama, Yousuf, Maitha'
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`give-back`](../give-back/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Chaining `map` and `join` with a callback.

### Implementation milestones

1. `namePlz(arr)` maps to names and joins with `, `.

### Independent test matrix

- [ ] Empty array returns an empty string.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Array.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/names-plz); original Git blob `749d92ee7d5ec8648d303e25987b86b47e5b38af`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
