## 🌟 Give Back

### Instruction

Declare a `giveBack` function which takes an argument and returns a new function that when
called will return the argument of the `giveBack` function

### Usage

```js
const give5 = giveBack(5)
const giveHello = giveBack('Hello')

console.log(give5()) // 5
console.log(giveHello()) // 'Hello'
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`funfunfunction`](../funfunfunction/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Returning functions (closures).

### Implementation milestones

1. `giveBack(x)` returns a function returning `x`.

### Independent test matrix

- [ ] Usage example.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/give-back); original Git blob `eff5a75760043ce094415dff0f101c913cde4dc5`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
