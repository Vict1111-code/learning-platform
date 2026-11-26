## verydisco-reverso

### Instructions

Create a `verydisco-reverso.mjs` script that:

- takes the name of a file (with the extension) as a first argument
- reads this file
- deciphers the content of this file by reversing it from the `very disco` mode
- prints the result in the console

For example:

- Reading the `verydisco` content of your `verydisco.txt` file would print `discovery` in console.

### Notions

- [Node file system: `readFile`](https://nodejs.org/api/fs.html#fs_fspromises_readfile_path_options)
- [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)
- [`Math.floor()` function](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/floor)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

`verydisco-forever`.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** Reading files and reversing a transformation. `readFile`, `try...catch`, reversing the half-swap with `Math.floor`.

### Implementation milestones

1. Read the file named in `process.argv[2]`.
2. For each word, split at `Math.floor(length / 2)` and swap back.
3. Print the decoded text; handle a missing file.

### Independent test matrix

- [ ] Decoding `verydisco` prints `discovery`.
- [ ] Round-trips with `verydisco` for odd and even word lengths.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [Node.js — fsPromises.readFile](https://nodejs.org/api/fs.html#fspromisesreadfilepath-options)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/verydisco-reverso); original Git blob `6bc48b04123d218668ec3407a08a52384d734de3`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
