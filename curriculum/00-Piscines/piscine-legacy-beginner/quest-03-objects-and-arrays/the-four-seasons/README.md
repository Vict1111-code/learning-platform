## The Four Seasons

Sometimes we don't need a key, we just want a list of things, JS has a special
type for that

### Arrays

Let's see an example of an `Array`:

```js
let numberArray = [
  10, // <- no keys !
  20,
  30,
  40,
]

// or for brievety, we often write them on a single line like so:
let numberArray = [10, 20, 30, 40]
```

`Arrays` are like objects but use `[]` square bracket delimiters and only
specify values.

The `key` of an element of an array is its position, starting from `0`. We call
that its `index`

So our `numberArray` is **roughly equivalent** to writing this object:

```js
let numberObject = {
  0: 10,
  1: 20,
  2: 30,
  3: 40,
}
```

### Instructions

You must declare a variable `seasons` that contains 4 strings, one for each
seasons.

Starting with Spring, like the work of the Maestro Vivaldi.

> BGM:
> [Antonio Vivaldi - Le Quattro Stagioni](https://www.youtube.com/watch?v=b4YNYf39mcg)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Objects in this quest.

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Array literals.

### Implementation milestones

1. Declare `seasons` starting with spring.

### Independent test matrix

- [ ] Four strings in order.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/the-four-seasons); original Git blob `fa027d5f80dae29fef9dcaf3cfee4448c37fcacb`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
