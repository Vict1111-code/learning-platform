## Hash160

### Instructions

Create a function `hash160` that takes one argument, expected to be a string, and returns the hash `sha256` of this argument hashed again with the `ripemd160` algorithm. The return value must be in a binary form.

Formally, it could be described as:

```
hash160 = sha256(ripemd160(input))
```

### Usage

```js
let hash = hash160('Ducks')
console.log(hash) // expected result : <Buffer de 5b 73 aa 85 84 02 d8 8c 36 d4 ff 85 29 65 d3 76 ac 6d 19>
```

### Notions

- [Node.js _crypto_](ttps://nodejs.org/docs/latest-v14.x/api/crypto.html)
- [Wikipedia: Hash_function](https://en.wikipedia.org/wiki/Hash_function)

---

## Skills, Tech Stack & Concepts

- **Original exercise focus:** Create a function hash160 that takes one argument, expected to be a string, and returns the hash sha256 of this argument hashed again with the ripemd160 algorithm. The return value must be in a binary form. Formally, it could be d
- **Concepts:** cryptographic hash composition, output encoding and fixed-length digests.
- **Tech stack:** Blockchain client/CLI, relevant cryptography or Web3 tooling specified by the exercise; Git and shell.
- **Prerequisites:** Command-line literacy, binary/hexadecimal encodings and basic cryptographic concepts; complete earlier quest exercises as appropriate.
- **Expected outcomes:** Follow source constraints, implement or demonstrate the required functionality, and explain correctness and security assumptions against the supplied audit criteria.
- **Difficulty:** Foundation–Intermediate (provisional).

## Curated Learning Resources

- [Task-specific primary reference](https://docs.python.org/3/library/hashlib.html)
- [Ethereum developer documentation](https://ethereum.org/en/developers/docs/)
- [Solidity documentation](https://docs.soliditylang.org/)

Original task links and references are retained above.

---

**Navigation:** [↑ Quest 1](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
