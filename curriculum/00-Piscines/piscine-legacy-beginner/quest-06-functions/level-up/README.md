## level up

You know now, in your function declarations, how to use arguments and returns.

Let's try to now use the `if` statements in a new function called `happy`. Here
is an example:

```js
let happy = (mood) => {
  if (mood === "happy") {
    return true;
  }
  return false;
};

let result1 = happy("happy");
let result2 = happy("sad");

console.log(result1); // true
console.log(result2); // false
```

Here we used the `if` statement, and two `return` keywords to alternate between
the result `true` or `false` depending whether the argument `mood` is equal to
the string `happy` or not. The possibilities are becoming limitless...

### Instructions

As Rick's robot, you are continuing your training to add yourself new ... skills
(I could have said functions). You want now to become a robot barista.

Define the function `shaker` which will take as arguments:

- `quantity`, which will be variable of type `Number`
- `fruit`, which will be a `String`
- `diet`, which will be a `Boolean`

`shaker` must return a `String`. Look at the examples below to understand how
`shaker` must mix its ingredients:

```js
console.log(shaker(1, "strawberry", true));
//'1 skinny strawberry milkshake'
console.log(shaker(2, "chocolate", false));
//'2 chocolate milkshakes'
console.log(shaker(2, "strawberry", true));
//'2 skinny strawberry milkshakes'
console.log(shaker(1, "chocolate", false));
//'1 chocolate milkshake'
```

Ps: watch out for your plurals!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`two-can-play-that-game`](../two-can-play-that-game/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Building a result string from several typed arguments.

### Implementation milestones

1. Implement `shaker(quantity, fruit, diet)` to match every example.

### Independent test matrix

- [ ] Each example in the statement.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Template literals](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/level-up); original Git blob `b035061f3d0159f9bc2b9849a23181cb4ffcabbf`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
