## 🌟 FunFunFunction

### Instruction

Declare an `exec` function that takes a function and call it

### Usage

```js
const showMessage = () => {
  console.log('Functions inside a function ?!')
}

exec(showMessage) // log 'Functions inside a function ?!'
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`spread-the-word`](../spread-the-word/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Functions as values.

### Implementation milestones

1. `exec(fn)` calls `fn`.

### Independent test matrix

- [ ] Usage example.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — First-class function](https://developer.mozilla.org/en-US/docs/Glossary/First-class_Function)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/funfunfunction); original Git blob `221f54456309f2b72d10761b3dc5c87578b7cf88`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
