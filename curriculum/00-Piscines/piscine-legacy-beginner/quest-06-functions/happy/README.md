## 🌟 Happy ?

### Notions

- [Includes](https://devdocs.io/javascript/global_objects/string/includes)
- [Conditional (ternary) Operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_Operator)

### Instructions

With all that you know now you are not a truly happy, efficient and independent
robot.

You have decided that if someone ask you the question `Are you happy ?` or
questions that includes the word `happy` you will always says that it is `true`.
To do so you will declare the function `happy` which takes only one argument and
returns a boolean.

Examples:

```js
console.log(happy('Are you happy ?')) // true
console.log(happy('Happy ?')) // true
console.log(happy('Are you happy!')) // false  -> this is not a question
console.log(happy('Are you sad ?')) // false  -> wrong question
```

Any other requests will be denied with a `false`. (if it is not a question of if
it does not have the word `happy`).

And because you aim for efficiency you will contruct your fonction without the
curlys brackets `{}` and without the keyword `return` or `if`.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`level-up`](../level-up/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** A function returning a boolean from `includes` (and a ternary).

### Implementation milestones

1. Return `true` only for questions about being happy, as the examples define.

### Independent test matrix

- [ ] Every example in the statement.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — String.prototype.includes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/includes)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/happy); original Git blob `c306b1e5173699006acae4283071de14e9364360`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
