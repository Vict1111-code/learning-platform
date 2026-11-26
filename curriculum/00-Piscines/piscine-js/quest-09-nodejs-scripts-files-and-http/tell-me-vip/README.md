## tell-me-vip

### Instructions

Create a `tell-me-vip.mjs` script that filters the guests who actually answered
'YES' to your invitation, and save this list in a `vip.txt` file.

The output must print one guest per line, in ascending alphabetic
order, and formated as following: `Number. Lastname Firstname` (starting from 1).

### Notions

- [Node file system: `readFile`](https://nodejs.org/api/fs.html#fs_fspromises_readfile_path_options)
- [Node path: `join`](https://nodejs.org/api/path.html#path_path_join_paths)
- [`JSON.parse()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse)
- [`Array.prototype.filter()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/filter)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

`tell-me-who`.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** Reading JSON files and filtering. `readFile` on many files, `path.join`, `JSON.parse`, filtering on `answer === 'yes'`, writing `vip.txt`.

### Implementation milestones

1. Read every guest JSON file in the directory.
2. Keep guests who answered yes.
3. Write the sorted, numbered list to `vip.txt`.

### Independent test matrix

- [ ] Only yes-answers appear.
- [ ] Format matches `tell-me-who`.
- [ ] Empty result writes an empty file rather than crashing.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [Node.js — path.join](https://nodejs.org/api/path.html#pathjoinpaths)
- [MDN — JSON.parse()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/tell-me-vip); original Git blob `2cec83e63fc5096d7de0a61e8abafc1f23e3ed3e`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
