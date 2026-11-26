## You pass butter

### Return values

We are now going to see how to declare a function that returns a value.

Let's say we declare the variable `ten` the following way.

```js
let ten = 5 + 5
console.log(ten) // 10
```

We could replace those `5` with a function that `returns` this value. Let's call
this function `returnsFive`. The only new concept is the `return` keyword. It
returns the specified value **and** stop the function execution.

```js
let returnsFive = () => {
  return 5
  //     ↖ the keyword `return`, returns the value right after it,
  //       in this case the number 5.
}
```

Now that the function is declared, we call it where we need it.

```js
let ten = returnsFive() + returnsFive()
console.log(ten) // 10
```

Now a question that you might ask yourself is: What if we had several `return`
keywords in the same function ? Well as mentioned before, the `return` also
stops the function execution. So only the first `return` would matter. In fact
that means that anything after the `return` would not be executed. Example:

```js
let returnsFive = () => {
  return 5 // ONLY this return is executed. Everything else is ignored.
  return 10 // not executed (useless)
  return 'I am useless' // not executed either
  console.log('I am also useless') // nor this one
}
let ten = returnsFive() + returnsFive()
console.log(ten) // 10
//exactly the same result as the previous example
```

As you may see, we get exactly the same result as the previous example.
`returnsFive` only returns `5`. :)

### Instructions

As Rick's robot, you now know your purpose. (Remember ? `'You pass butter.'`)

Define the function `passButter` that returns the string `'The butter'`.

![robot](https://media.discordapp.net/attachments/489466992286498816/828181031991377930/butter-disapointed.png?width=717&height=241)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`what-is-my-purpose`](../what-is-my-purpose/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** `return` values.

### Implementation milestones

1. `passButter` returns `'The butter'`.

### Independent test matrix

- [ ] Returns, not logs.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — return](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/you-pass-butter); original Git blob `56f73d037cac0ceb5fa3493db7bbf6c0a4846dc1`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
