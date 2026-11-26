## verydisco-forever

### Instructions

Create a `verydisco-forever.mjs` script that does exactly the same as you `verydisco` script, but writes the result in a `verydisco-forever.txt` file instead of printing it in the console.

### Notions

- [Node file system: `writeFile`](https://nodejs.org/api/fs.html#fs_fspromises_writefile_file_data_options)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

`verydisco`.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** Writing files. `fs/promises` `writeFile`, async/await at module top level, reusing your transformation.

### Implementation milestones

1. Reuse the `verydisco` logic.
2. Write the result to `verydisco-forever.txt` instead of printing it.
3. Await the write and surface errors.

### Independent test matrix

- [ ] The file is created with exactly the transformed text.
- [ ] Running twice overwrites rather than appends.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [Node.js — fsPromises.writeFile](https://nodejs.org/api/fs.html#fspromiseswritefilefile-data-options)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/verydisco-forever); original Git blob `41fbec59f17c7174837ebb934870ec4ad20984b2`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
