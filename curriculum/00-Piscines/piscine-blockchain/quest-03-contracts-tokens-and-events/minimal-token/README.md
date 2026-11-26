## Minimal Token

It is now time to create our first token. We will start with a minmal implementation of a token.

### Instructions

- Create a Smart Contract `MinimalToken`

- Create a `constructor` function that takes a positive number as parameter and give an initial balance of tokens to the contract deployer.

- Create a public function `balanceOf(address)` to retrieve the balance of each user given an address

_Hint: You can declare a variable public to have an implicit public getter function of the same name._

- Create a function `transfer(address,uint)` that takes as parameters an address and a positive integer and, providing the sender has sufficient funds, moves the token to the provided address.

### Resources

- [solidity docs](https://docs.soliditylang.org/)
- [learn X in Y](https://learnxinyminutes.com/docs/solidity/)
- [Remix IDE](https://remix.ethereum.org)
- [hardhat](https://hardhat.org)

### Relevance

This is a minimal functionning token.

---

## Skills, Tech Stack & Concepts

- **Exercise focus:** Minimal Token It is now time to create our first token. We will start with a minmal implementation of a token. Instructions - Create a Smart Contract MinimalToken - Create a constructor
- **Concepts:** token contract basics, input validation, integrity and safe testing.
- **Tech stack:** Ethereum/EVM tools, Solidity or source-specified scripting language and node client as required by the original instructions.
- **Prerequisites:** Blockchain accounts, hash functions and transactions; for token exercises, basic Solidity and contract deployment.
- **Expected understanding:** Explain the data or contract interface, validate success and failure cases, verify results on a safe local/test network and satisfy the supplied audit criteria.
- **Estimated difficulty:** Intermediate (subject to specification review).

## Curated Learning Resources

- [Ethereum transactions](https://ethereum.org/en/developers/docs/transactions/)
- [Ethereum JSON-RPC](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Solidity documentation](https://docs.soliditylang.org/)

Original exercise resources remain above.

---

**Navigation:** [↑ Quest 3](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
