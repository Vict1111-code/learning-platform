## Eventful Token

### Instructions

- Create a Smart Conctract named `EventfulToken`
- Like MinimalToken, its constructor takes as parameter an amount that is given initially to the deployer.
- Create an event `Transfer(address indexed , address indexed, uint)` that returns the address from which the funds where transferred (the variable should be called `sender`), the address of the `recipient` and the `amount` of the transfer. Trigger the event within the transfer function. N
- Create an event `Minting(address, amount)` that returns the `address` `recipient` to which token were minted and the `amount` of tokens created. Trigger the event when appropriate.

### Hint

The `indexed` keyword will facilitate the filtering by this field of the event in later exercises.

### Notions

- [solidity docs](https://docs.soliditylang.org/)
- [learn X in Y](https://learnxinyminutes.com/docs/solidity/)
- [Remix IDE](https://remix.ethereum.org)
- [hardhat](https://hardhat.org)

---

## Skills, Tech Stack & Concepts

- **Exercise focus:** Eventful Token Instructions - Create a Smart Conctract named EventfulToken - Like MinimalToken, its constructor takes as parameter an amount that is given initially to the deployer. - Creat
- **Concepts:** token contracts and event logging, input validation, integrity and safe testing.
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
