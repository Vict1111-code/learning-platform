## Squared

`.filter` is not the only useful array method that do loops for you.

### `map`

The `.map` method is another very powerful tool once mastered, let's see it in
action:

```js
const time10 = [1, 2, 3, 4, 5].map((num) => {
  return `#${num}`
})

console.log(time10) // [`#1`, `#2`, `#3`, `#4`, `#5`]
```

Map takes a function and apply it to each elements of the array.

Note that map will never change the number of element of the array

For example if your function return nothing:

```js
const nothingX3 = [1, 2, 3].map((num) => {
  // Not doing anything today...
})

console.log(nothingX3) // [undefined, undefined, undefined]
```

We still get an array of 3 elements, but they are `undefined`.

You should use map everytime you want to repeat the same action for all
elements.

### Instructions

Declare a function `toSquares` that takes an array of numbers and return an
array of those squared numbers

**Example:**

```js
const result = toSquares([1, 2, 3, 4])

console.log(result) // [1, 4, 9, 16]
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`extremes`](../extremes/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Transforming arrays (`map`).

### Implementation milestones

1. `toSquares` returns a new array.

### Independent test matrix

- [ ] Input unchanged.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Array.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/squared); original Git blob `0b5052dfd619f01a61c943156c4ef505da1b8c52`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
