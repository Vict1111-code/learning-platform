## hash-file

### Instructions

Create a function `hashFile(fpath)` that given the name of a file in the current folder, expected to be a string, returns the hash `sha256` of the content of this file as a string.

Here an example on how you should make your function used from external scripts:

```js
exports.hasFile = ...
```

### Usage

Here below an example of `main.js` script to test the usage of the `hashFile` function:

```js
const hash = await hashFile('textfile.txt')
console.log(hash)
```

And its usage:

```console
$ cat textfile.txt
Sometimes science is more art than science.$
Sometimes science is more art than science.
$ node main.js
bd9ecabfb0c9a310cbca5ef1dd6456486236ba58a1d8a4eaf2b0a40283525cd9
$
```

### Notions

- [Node.js _crypto_ hash](https://nodejs.org/docs/latest-v14.x/api/crypto.html#crypto_class_hash)
- [Node.js _fs.readFile_](https://nodejs.org/api/fs.html#filehandlereadfileoptions)
- [Wikipedia: Hash_function](https://en.wikipedia.org/wiki/Hash_function)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create a function hashFile(fpath) that given the name of a file in the current folder, expected to be a string, returns the hash sha256 of the content of this file as a string. Here an example on how you should make your function used from external s
- **Core concepts:** Cryptographic hashing, integrity verification, encoding and safe file handling.
- **Tech stack:** cryptographic hashing tools, shell and required blockchain tooling.
- **Prerequisites:** Basic tooling and foundational concepts from earlier quests; consult the original instructions for additional constraints.
- **Expected learning:** Explain requirements and concepts, complete the specified work independently, and review the audit's edge cases and quality criteria.

## Learning Resources

- [Ethereum accounts](https://ethereum.org/en/developers/docs/accounts/)
- [Ethereum developer docs](https://ethereum.org/en/developers/docs/)

---

**Navigation:** [↑ Quest 1](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
