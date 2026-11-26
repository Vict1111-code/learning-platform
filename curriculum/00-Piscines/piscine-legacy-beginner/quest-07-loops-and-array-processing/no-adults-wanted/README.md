## No Adults Wanted

### `filter`

In JS most of the time, a loop is not needed and specials array methods can help
doing the heavy work.

The first one we are going to see is the `filter` array method:

```js
let values = [1, 23, 3, 43, 78, 9, 23, 12]

let isOver20 = (value) => {
  if (value > 20) {
    return true
  }
}

let valuesUnder10 = values.filter(isOver20)

console.log(valuesUnder10) // [23, 43, 78, 23]
```

In this case, `values` is an array and the `.filter` method is used to filter
only those that are over `20`.

This is achieved by giving `filter` a special function that will return `true`
if we want to keep this value or not.

Filtering is the best way to remove elements from an array, when you only need
to do a selection but not modify them.

### Instructions

Create a function `childrenOnly` that takes an array of numbers and returns only
those that are lower than 18

**Example:**

```js
const result = childrenOnly([12, 11, 23, 44, 10])

console.log(result) // [12, 11, 10]
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`squared`](../squared/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Filtering arrays.

### Implementation milestones

1. `childrenOnly` keeps numbers below 18.

### Independent test matrix

- [ ] 18 is excluded.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Array.prototype.filter()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/filter)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/no-adults-wanted); original Git blob `10f453fe3e073703438332e7773ea3b732393d4d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
