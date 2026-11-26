## Pronoun

### Instructions

Create a function named `pronoun` that accepts a string as its parameter.
This function should return an object where each key is a personal pronoun found in the string. The value of each key should be a sub-object containing:

- a `word` array, which includes the first word that follows each occurrence of the pronoun (excluding other pronouns)
- a `count` property, indicating how many times the pronoun appears in the string.

> Note: If the word that follows a pronoun is also a pronoun, it should be ignored and not included in the word array.

Pronouns:

- i
- you
- he
- she
- it
- they
- we

#### Example

```js
const ex = 'Using Array Destructuring, you you can iterate through objects easily.'

{ you: { word: [ 'can' ], count: 2 } }

const ex = 'If he you want to buy something you have to pay.'

{
  he: { word: [], count: 1}
  you: { word: [ 'want', 'have' ], count: 2 }
}

```

---

## Skills, Tech Stack & Concepts

- **Original exercise focus:**  Pronoun Instructions Create a function named pronoun that accepts a string as its parameter. This function should return an object where each key is a personal pronoun found in the string. The value of each key should be a s
- **Core concepts:** JavaScript data processing, algorithms, and control-flow reasoning.
- **Tech stack:** JavaScript, ECMAScript standard built-ins and task-specified runtime.
- **Prerequisites:** Variables, functions, strings, array/object operations and earlier basic quests.
- **Expected outcomes:** Produce exactly the specified results, identify unusual input types, test edge cases and explain any algorithmic complexity.
- **Estimated difficulty:** Intermediate (provisional).

## Learning Resources

- [MDN Objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects)
- [MDN Arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [JavaScript.info](https://javascript.info/)

---

**Navigation:** [↑ Quest 4](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
