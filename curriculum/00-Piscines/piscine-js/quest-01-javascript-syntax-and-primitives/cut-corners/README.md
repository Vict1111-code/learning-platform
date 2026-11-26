## Cut Corners

### Instructions

Create some functions which behave like JavaScript's `Math` rounding functions:

- `round`: which behaves similar to `Math.round()`.
- `ceil`: which behaves similar to `Math.ceil()`.
- `floor`: which behaves similar to `Math.floor()`.
- `trunc`: which behaves similar to `Math.trunc()`.

> Some restrictions apply:
>
> - You may not use strings conversion to do it
> - No bitwise operator
> - No `%` operator

### Usage

```js
const nums = [3.7, -3.7, 3.1, -3.1]
console.log(nums.map(round))
console.log(nums.map(floor))
console.log(nums.map(trunc))
console.log(nums.map(ceil))
```

Output:

```console
[ 4, -4, 3, -3 ]
[ 3, -4, 3, -4 ]
[ 3, -3, 3, -3 ]
[ 4, -3, 4, -3 ]
```

### Notions

- [Math](https://devdocs.io/javascript/global_objects/math)

### Code provided

> The provided code will be added to your solution, and does not need to be submitted.

```js
Math.round = Math.ceil = Math.floor = Math.trunc = undefined
```

---

## Skills, Tech Stack & Concepts

- **Source task focus:** Create some functions which behave like JavaScript's Math rounding functions: - round : which behaves similar to Math.round() . - ceil : which behaves similar to Math.ceil() . - floor : which behaves similar to Math.floor() . - trunc :
- **Skills and concepts:** JavaScript objects, functions, control flow and data processing.
- **Tech stack:** JavaScript, source-specified browser/Node.js runtime, HTML/DOM when required.
- **Prerequisites:** JS functions, arrays, strings, objects and control flow; events for UI-oriented exercises.
- **Expected outcome:** Meet source requirements, demonstrate correct value/event handling, check edge cases and explain decisions.
- **Estimated difficulty:** Intermediate (provisional).

## Learning Resources

- [MDN JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)
- [MDN DOM Introduction](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction)
- [JavaScript.info browser document and events](https://javascript.info/document)

---

**Navigation:** [↑ Quest 1](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
