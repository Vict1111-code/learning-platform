## Go to 11

### Looping with the `while` keyword

Loops are one of the last missing basic blocks of programing left to learn,
let's see it in action:

```js
while (count < 30) {
  // Code to be repeated here
}
```

As you can see, it is exactly like an `if`, we have a scope `{}` and a
`(condition)` just a new keyword.

Unlike the `if` however, the code inside the scope will be executed as long as
the condition is `true`

It is easy to get stuck in an never ending loop as if your condition is never
`false` you will always be stuck in a loop

As such it is common to have some kind of iteration inside our looping code:

```js
while (count < 30) {
  count = count + 1
}
```

Now everytime our code is executed, the value of `count` will be `incremented`
by `1`, until it reach `30` and stop.

> If your code is stuck in an infinite loop, you can do a Ctrl+C shortcut in the
> terminal to interrupt the code

### Instructions

Write a function `goTo11` that takes a `start` number argument and call
`console.log` on each numbers from the `start` (included) up to and including
`11`.

If the `start` is higher than `11` your function must do nothing.

[These go to Eleven... — "This is Spinal Tap" (1984)](https://www.youtube.com/watch?v=hW008FcKr3Q)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 6.

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** `while` loops.

### Implementation milestones

1. Log from `start` to 11 inclusive; do nothing above 11.

### Independent test matrix

- [ ] Start 11 and 12.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — while](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/while)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/go-to-11); original Git blob `dd90a445b5295fc3ada8c2d6e3297a2e1fe1fe8a`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
