## verydisco

### Instructions

Create a `verydisco.mjs` script that :

- takes the 1st argument from the command line (after the program name)
- makes it very disco:
  - cut each word from this argument in 2 (rounded up),
  - re-compose a word by concatenating the chunks in the other order
- display the result in console

If the argument passed is a sentence, each word of the sentence must be "very disco".

For example:

- `discovery` would print `verydisco` (🕺🏼) in console.
- `Node is awesome` would print `deNo si omeawes` in the console.

### Notions

- [Node process: `argv`](https://nodejs.org/docs/latest/api/process.html#process_process_argv)
- [nan-academy.github.io/js-training/examples/methods.js](https://github.com/nan-academy/js-training/blob/master/examples/methods.js)
- [`slice()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/slice)
- [`includes()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/includes)
- [`split()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/split)
- [`join()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/join)
- [`Math.ceil()` function](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/ceil)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 04 string methods (`slice`, `split`, `join`) and running scripts with Node.js.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** Command-line arguments and string transformation. Node.js ES modules (`.mjs`), `process.argv`, splitting words in half with `Math.ceil`, recombining and printing.

### Implementation milestones

1. Read `process.argv[2]`; handle a missing argument gracefully.
2. Split each word at `Math.ceil(length / 2)` and swap the halves.
3. Apply per word for sentences and join with single spaces.

### Independent test matrix

- [ ] `node verydisco.mjs discovery` → `verydisco`.
- [ ] `node verydisco.mjs "Node is awesome"` → `deNo si omeawes`.
- [ ] Odd and even word lengths, one-letter words.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [Node.js — process.argv](https://nodejs.org/api/process.html#processargv)
- [MDN — String.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/slice)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/verydisco); original Git blob `bae720d34d49d2d2b0b69414b80579a649d404eb`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
