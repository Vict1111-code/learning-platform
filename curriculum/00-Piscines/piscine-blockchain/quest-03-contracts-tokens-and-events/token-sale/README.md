## Token Sale

One way to distribute our token is to sell it. We will set a fixed price for each token. The tokens will have to be send to the Smart Contract by their owner initally.

### Instructions

- Create a Smart Contract `TokenSale`

- The contract imports MinimalToken

- Create a `constructor` function that takes as parameter the address of a deployed `MinimalToken` and the price of a token (in wei).

- Create a public payable function `buy()` that sends to the buyer token proportionally to the value send.

- Create a public function `getPrice()` that returns the price of the token.

- Create a public function `collect()` that allows the initial deployer of the contract to collect the proceedings from the sale

### Resources

- [solidity : import"](https://docs.soliditylang.org/en/v0.8.4/layout-of-source-files.html)

---

## Skills, Tech Stack & Concepts

- **Focus and concepts:** token issuance, pricing and transfers, smart contract interfaces, testing and security.
- **Tech stack:** Solidity/Web3 and wallet or local-node tools only where required by the original task.
- **Prerequisites:** Accounts and transactions, public/private keys, smart contract invocation, test networks and validation.
- **Expected learning:** Translate the original specification into secure contract and client behavior, verify state changes, handle errors and justify design decisions.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Curated Learning Resources

- [Ethereum developer documentation](https://ethereum.org/en/developers/docs/)
- [Solidity by Example](https://solidity-by-example.org/)
- [OpenZeppelin contracts documentation](https://docs.openzeppelin.com/contracts/)
- [MetaMask developer documentation](https://docs.metamask.io/)

Original instructions and audit material remain intact.

---

**Navigation:** [↑ Quest 3](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
