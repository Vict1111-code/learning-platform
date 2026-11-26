## Read a Secret (Optional)

### Instructions

Create a web page, `read-secret.html` that loads an ethereum library, connects to ethereum testnet `Sepolia` and displays a secret contained in a smart contract.

The smart contract is available at the address `0x467782A5ab90af6baA6f8af0b4E69A7Ddb197fF0` on Sepolia testnet. It contains one function `getSecret()` that returns a string.

You might use the following interface :

```js
const abi = ['function getSecret() view returns (string)']
```

⚠️ As the test does not reach the internet:

- Store in a hardcoded manner the result in an element with `storedSecret` as id.
- Detect when internet is not available and skip the connection to the provider.

### Notions

- [ethers contract](https://docs.ethers.io/v5/api/contract/contract/)
- [Infura](https://infura.io/)
- [Alchemy](https://www.alchemy.com/supernode)
- [web3](https://web3js.readthedocs.io/en/v1.3.4/web3-eth.html)

### Relevance

Reading your first smart contract.

---

## Skills, Tech Stack & Concepts

- **Original exercise focus:** Read a Secret (Optional) Instructions Create a web page, read-secret.html that loads an ethereum library, connects to ethereum testnet Sepolia and displays a secret contained in a smart contract. The smart contract is availabl
- **Concepts:** safe handling of sensitive keys, secrets and configuration.
- **Tech stack:** Blockchain client/CLI, relevant cryptography or Web3 tooling specified by the exercise; Git and shell.
- **Prerequisites:** Command-line literacy, binary/hexadecimal encodings and basic cryptographic concepts; complete earlier quest exercises as appropriate.
- **Expected outcomes:** Follow source constraints, implement or demonstrate the required functionality, and explain correctness and security assumptions against the supplied audit criteria.
- **Difficulty:** Foundation–Intermediate (provisional).

## Curated Learning Resources

- [Task-specific primary reference](https://owasp.org/www-project-cheat-sheets/)
- [Ethereum developer documentation](https://ethereum.org/en/developers/docs/)
- [Solidity documentation](https://docs.soliditylang.org/)

Original task links and references are retained above.

---

**Navigation:** [↑ Quest 1](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
