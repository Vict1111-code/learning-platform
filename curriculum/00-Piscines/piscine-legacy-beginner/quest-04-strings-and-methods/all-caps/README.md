## ALL CAPS

### Methods

Methods are a special kind of functions, they are functions called **from**
another value.

So that's what the `.` in `console.log` is for, we call the function `log`
**from** the `console`, so it will run its actions using the console.

Now every value types have methods in JS, for example, numbers have a special
`toFixed` method that allows you to specify how many decimals you want when you
convert them to string:

```js
let thirdOf10 = 10 / 3
console.log(thirdOf10) // -> 3.3333333333333335 that's a lot of precision...
console.log(thirdOf10.toFixed(3)) // -> '3.333' that's quite enough !
console.log(thirdOf10.toFixed()) // -> with no argument, we get just '3'
```

So here in that second to last line we call `toFixed` from the value of the
variable `thirdOf10`, with the argument `3`, saying that we want 3 decimal
numbers in our string conversion.

Since they are functions, they can also return values.

### Instructions

One of the value with the most methods are strings, you can do a lot of things
with them.

For this exercise you will have to use the methods `toUpperCase` and
`toLowerCase` from the provided variable `message`.

- Create a `noCaps` variable of the value of `message` but in lower case.
- Create an `allCaps` variable of the value of `message` but in upper case.

> Just remember ALL CAPS when you spell the man name \
> ― MF DOOM


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 3.

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Case methods.

### Implementation milestones

1. `noCaps` and `allCaps` from `message`.

### Independent test matrix

- [ ] Original `message` unchanged.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — String.prototype.toUpperCase()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toUpperCase)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/all-caps); original Git blob `36ef3b9d2cd03479b3f4b272fb5d91acd024fd14`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
