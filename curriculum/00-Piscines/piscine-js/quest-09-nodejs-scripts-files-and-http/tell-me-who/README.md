## tell-me-who

### Instructions

Create a `tell-me-who.mjs` script that takes your directory path as an argument
and print the names of all the guests in the
console.

The output must print one guest per line, in ascending alphabetic order, and
formated as following: `Number. Lastname Firstname` (starting from 1).

### Notions

- [Node file system: `readdir`](https://nodejs.org/api/fs.html#fs_fspromises_readdir_path_options)
- [`Promise.all()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all)
- [`Array.prototype.map()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map)
- [`String.prototype.split()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/split)
- [`Array.prototype.join()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/join)
- [`String.prototype.slice()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/slice)
- [`String.prototype.concat()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/concat)
- [`Array.prototype.sort()` method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

`tell-me-how-many`.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** Transforming file names into sorted output. `readdir`, string parsing of `Firstname_Lastname.json`, sorting, numbered output.

### Implementation milestones

1. List the guest files.
2. Turn each file name into `Lastname Firstname`.
3. Sort ascending and print `1. Lastname Firstname` per line.

### Independent test matrix

- [ ] Output order and numbering match the statement format exactly.
- [ ] Non-JSON files are not treated as guests.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [MDN — Array.prototype.sort()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort)
- [MDN — Promise.all()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/tell-me-who); original Git blob `431bc8fda713f550b1f0420c3641f85f785e25f6`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
