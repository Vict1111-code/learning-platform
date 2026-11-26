## Signer

Elliptic curve cryptography is used in most blockchain projects to sign transactions. Using Node.js base library we will practise simple signatures.

### Instructions

- Create a function `init()` that generates a cryptographic key pair on any elliptic curve and returns the public key in any format.

- Create a function `signer(message)` that takes as arguments a message and returns the signature of the message (using the `sha256` algorithm and the keys generated with init).

- create a function `verifier(message, pubKey, signature)` that takes as arguments a message, a public key and a signature and returns a boolean if the signature is valid.

### Usage

```js
const message = 'This is a message to sign'
const pubKey = init()
const signature = signer(message)
console.log(verifier(message, pubKey, signature))
// expected result :
// true
```

### Notions

- [Module crypto, sign](https://nodejs.org/docs/latest-v14.x/api/crypto.html#crypto_class_sign)
- [ECDSA](https://cryptobook.nakov.com/digital-signatures/ecdsa-sign-verify-messages)

---

## Skills, Tech Stack & Concepts

- **Original exercise focus:** Signer Elliptic curve cryptography is used in most blockchain projects to sign transactions. Using Node.js base library we will practise simple signatures. Instructions - Create a function init() that generates a cryptographic k
- **Concepts:** digital signatures, public-key cryptography and verification.
- **Tech stack:** Blockchain client/CLI, relevant cryptography or Web3 tooling specified by the exercise; Git and shell.
- **Prerequisites:** Command-line literacy, binary/hexadecimal encodings and basic cryptographic concepts; complete earlier quest exercises as appropriate.
- **Expected outcomes:** Follow source constraints, implement or demonstrate the required functionality, and explain correctness and security assumptions against the supplied audit criteria.
- **Difficulty:** Foundation–Intermediate (provisional).

## Curated Learning Resources

- [Task-specific primary reference](https://ethereum.org/en/developers/docs/transactions/)
- [Ethereum developer documentation](https://ethereum.org/en/developers/docs/)
- [Solidity documentation](https://docs.soliditylang.org/)

Original task links and references are retained above.

---

**Navigation:** [↑ Quest 1](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
