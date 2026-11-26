## Seeker of Truth

### Truthy and Falsy

In JS, all values are either **truthy** or **falsy**, this means if used in a
condition, truthy values will validate the condition while falsy values would
not.

Here is the list of falsy values:

- `undefined` and `null`
- the numbers `0` and `NaN`
- the empty string `''`
- and the boolean `false` of course

All other values are truthy, note that empty arrays and empty objects are
truthy, but the empty string is not.

```js
if ('') {
  console.log('Since empty string are falsy, this will never log')
}

if ('hello') {
  console.log('this will always log as the string is not empty')
}
```

### Operator `!`

The `!` (NOT operator) can be used to convert a truthy value to `false` or a
falsy value to `true`.

example:

```js
let money = 0
let noMoney = !money

console.log(noMoney) // true
```

In this case, 0 is falsy, so the `!` return the value `true`

### Instructions

Seek the truth and claim your verdict !

- Log `'The truth was spoken.'` if the value of the provided variable `truth` is
  truthy
- Log `'Lies !!!!'` if the value of the provided variable `truth` is falsy


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`griswold-the-blacksmith`](../griswold-the-blacksmith/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Truthy and falsy values.

### Implementation milestones

1. Log the right message for `truth`.

### Independent test matrix

- [ ] `0`, `''`, `null`, `NaN` are falsy; `'0'` is truthy.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/seeker-of-truth); original Git blob `8e9be254af6e496dfa391fbbbbbc8a32895fc50d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
