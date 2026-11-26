## Random Wallet

You will have to create a simple web-based wallet.

### Instructions

- Create a web page, `randomWallet.html` that loads an ethereum library and connects to a local node `http://localhost:8545`.
- When loaded the page generates a new wallet.
- The address of the wallet is displayed in an HTML element with id `address`.
- The balance of this address is displayed in an HTML element with id `balance`.
- A button, with id `refreshBalance` refreshes the balance.

![image](baseWallet.png)

### Hint

You might need to send Ether from one of the default accounts of your local node to test the wallet. You could use the `send ether` exercise from the prior quest.

### Notions

- [ethers : wallet](https://docs.ethers.io/v5/api/signer/#Wallet)
- [web3 : accounts](https://web3js.readthedocs.io/en/v1.3.4/web3-eth-accounts.html)

---

## Skills, Tech Stack & Concepts

- **Original exercise focus:** Random Wallet You will have to create a simple web-based wallet. Instructions - Create a web page, randomWallet.html that loads an ethereum library and connects to a local node http://localhost:8545 . - When loaded the page gen
- **Concepts:** key generation, entropy, private-key security and wallet derivation.
- **Tech stack:** Blockchain client/CLI, relevant cryptography or Web3 tooling specified by the exercise; Git and shell.
- **Prerequisites:** Command-line literacy, binary/hexadecimal encodings and basic cryptographic concepts; complete earlier quest exercises as appropriate.
- **Expected outcomes:** Follow source constraints, implement or demonstrate the required functionality, and explain correctness and security assumptions against the supplied audit criteria.
- **Difficulty:** Foundation–Intermediate (provisional).

## Curated Learning Resources

- [Task-specific primary reference](https://ethereum.org/en/developers/docs/accounts/)
- [Ethereum developer documentation](https://ethereum.org/en/developers/docs/)
- [Solidity documentation](https://docs.soliditylang.org/)

Original task links and references are retained above.

---

**Navigation:** [↑ Quest 1](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
