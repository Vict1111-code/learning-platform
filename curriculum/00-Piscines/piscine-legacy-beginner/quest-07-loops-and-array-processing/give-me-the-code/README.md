## Give me the code

### Instructions

Create a `jsFileOnly` function that takes an array of filenames (strings) and
only keeps those that are ending with `.js`

**Example:**

```js
const result = jsFileOnly([
  'essay.docx',
  'index.html',
  'info.txt',
  'lib.js',
  'README.md',
  'script.js',
])

console.log(result) // ['lib.js', 'script.js']
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`no-adults-wanted`](../no-adults-wanted/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Filtering strings with `endsWith`.

### Implementation milestones

1. `jsFileOnly` keeps names ending with `.js`.

### Independent test matrix

- [ ] `.json` is excluded.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — String.prototype.endsWith()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/endsWith)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/give-me-the-code); original Git blob `3e675f6b1c21aadbaf280d4f28c4633af972ecb0`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
