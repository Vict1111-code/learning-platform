## Special Promo 🎟️

### `&&` (the AND operator)

This operator is used to group conditions:

```js
if (user.role === 'admin' && user.available === 'now') {
  console.log('Admin', user.name, 'is available and will help you now !')
}
```

Here, the code will only show the message if **both** conditions are true.

### Instructions

Your traveling company have a new special promo for members between 18 and 25
years old.

Write the `if` condition that will check if the user can benefit the promotion:

- `user.age` must be at least `18`
- `user.age` must be lesser or equal to `25`
- `user.activeMembership` must be `true`

If all of those conditions are true, `console.log` the message
`You can benefit from our special promotion`


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`what-else`](../what-else/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Combining conditions with `&&`.

### Implementation milestones

1. Log the message only when all three conditions hold.

### Independent test matrix

- [ ] Ages 17, 18, 25, 26; inactive membership.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Logical AND](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/special-promo); original Git blob `b2d83b4be517a559e26e13d46ae7d6f1cd1d8d43`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
