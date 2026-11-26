## Flow

### Instructions

Create the function named `flow` that will act like the `_.flow([funcs])` from lodash.

### Example

```js
const square = (nbr) => nbr * nbr
const add2Numbers = (nbr1, nbr2) => nbr1 + nbr2

const flowedFunctions = flow([add2Numbers, square])
flowedFunctions(2, 3) // -> 25
```

### Notions

- [lodash.com/docs/4.17.15#flow](https://lodash.com/docs/4.17.15#flow)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create the function named flow that will act like the _.flow([funcs]) from lodash.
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
