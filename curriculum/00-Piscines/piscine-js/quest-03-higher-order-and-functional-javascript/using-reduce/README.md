## Using Reduce

### Instructions

Create the following functions:

> Your solutions **must** use `reduce`.

- `adder`: accepts an array of numbers, and returns the sum as a `number`.

- `sumOrMul`: accepts an array of numbers and adds or multiplies its elements depending on whether the element is odd or even. Even = multiply. Odd = add.

- `funcExec`: accepts an array of functions and executes them using `reduce`, returning the result.

> Each function may accept an optional argument, which should be the initial value for the function's execution.

#### Example:

```js
sumOrMul([1, 2, 3, 5, 8], 5) // (((((5 + 1) * 2) + 3) + 5) * 8) -> 160
```

### Notions

- [Array.prototype.reduce](https://devdocs.io/javascript/global_objects/array/reduce)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Using Reduce Instructions Create the following functions: > Your solutions must use reduce . - adder : accepts an array of numbers, and returns the sum as a number . - sumOrMul : accepts an array of number
- **Concepts:** higher-order functions, callback contracts and functional composition.
- **Tech stack:** JavaScript, standard ECMAScript collections and callbacks, source-specified runtime.
- **Prerequisites:** Arrays, functions, loops, parameters and objects.
- **Expected outcome:** Explain iteration versus transformation, immutability and callback behavior, match the required interface and test edge cases.
- **Estimated difficulty:** Intermediate (provisional).

## Learning Resources

- [MDN Array reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [MDN Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)
- [JavaScript.info: Array methods](https://javascript.info/array-methods)

---

**Navigation:** [↑ Quest 3](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
