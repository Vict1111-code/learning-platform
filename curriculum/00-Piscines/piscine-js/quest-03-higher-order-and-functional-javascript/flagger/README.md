## Flagger

### Instructions

Create a function named `flags` that receives an object and returns the specific aliases and descriptions from the properties of that object.

The `help` flag:

- Must be present in the **output** by default.
- When not present in the input, it should return the description of all flags.
- When present in the input, it specifies the descriptions of the flags that are passed to `help`. (ex: `help: ['divide']`)

#### Example:

```js
{
  multiply: 'multiply the values',
  divide: 'divides the values',
  help: ['divide']
}
```

and outputs :

```js
{
  alias: { h: 'help', m: 'multiply', d: 'divide'}
  description: '-d, --divide: divides the values',
}
```

---

## Skills, Tech Stack & Concepts

- **Source task focus:**  Flagger Instructions Create a function named flags that receives an object and returns the specific aliases and descriptions from the properties of that object. The help flag: - Must be present in the output by defau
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

**Navigation:** [↑ Quest 3](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
