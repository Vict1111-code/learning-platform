## tell-me-how-many

### Instructions

Your very favorite person's birthday is coming soon. So you've decided to
organize a very special party 🥳🪅🎤

Invitations have been sent for a while...

Good news: answers are back! Psst: Sorry buddy, we didn't count it, you've been
too generous. But we saved every one of them as a file in a special directory for
you. Have fun!

Create a `tell-me-how-many.mjs` script that:

- Take a relative or absolute directory path as argument from the command line.
- Read this directory path.
- Get the number of entries in this directory.
- Print the result in console.

If there is no argument passed, the script must execute itself in the current
directory

### Notions

- [Node file system: `readdir`](https://nodejs.org/api/fs.html#fs_fspromises_readdir_path_options)

### Provided files

Download [`guests.zip`](./resources/guests.zip)
to have at your disposal the `guests` directory containing the files to count in
your script. You must save it in your `tell-me-how-many` exercise directory to test
your script on it.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

`verydisco-reverso`.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** Reading directories. `readdir`, relative vs absolute paths, defaulting to the current directory.

### Implementation milestones

1. Unzip the provided [`guests.zip`](./resources/guests.zip) next to your script.
2. Read the directory from `process.argv[2]` or `.`.
3. Print the number of entries.

### Independent test matrix

- [ ] Correct count for the `guests` directory.
- [ ] No argument counts the current directory.
- [ ] Absolute and relative paths both work.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [Node.js — fsPromises.readdir](https://nodejs.org/api/fs.html#fspromisesreaddirpath-options)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/tell-me-how-many); original Git blob `6500570e8b057d07c40f801c4bb0b86182fdf998`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
