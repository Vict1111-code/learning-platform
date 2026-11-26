## Currify

### Instructions

Create the function `currify` that will curry any functions put as argument.

example:

```js
const mult2 = (el1, el2) => el1 * el2
console.log(mult2(2, 2)) // result expected 4

const mult2Curried = currify(mult2)

console.log(mult2Curried(2)(2)) // result expected 4
// (same result, with a function that has technically only one argument)
```

### Notions

- [stackoverflow.com/questions/36314/what-is-currying](https://stackoverflow.com/questions/36314/what-is-currying)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create the function currify that will curry any functions put as argument. example: 
- **Concepts:** conditionals, comparisons, loops, strings and functions.
- **Tech stack:** JavaScript, source-specified runtime, browser/Node.js tools where applicable.
- **Prerequisites:** Values, functions, conditions and basic arrays or strings.
- **Expected outcome:** Implement exact source requirements, avoid implicit type errors, verify normal and boundary cases and explain the solution.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [MDN Loops and iteration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration)
- [MDN Indexed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections)
- [JavaScript.info](https://javascript.info/)

---

**Navigation:** [↑ Quest 3](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
