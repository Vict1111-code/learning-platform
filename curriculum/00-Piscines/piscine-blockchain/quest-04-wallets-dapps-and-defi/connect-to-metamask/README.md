## Connect To MetaMask

### Instructions

Create a web page, `connectToMetaMask.html` that :

- Loads an ethereum JavaScript Library. It should be the only JavaScript library.
- Contains a `Connect` button that triggers metamask to ask the user to connect an account.
- Once connected, the page displays :
  - the address of the account
  - the balance of this account
- Contains a button `Refresh balance` that refreshes the balance.

**Note on vocabulary** :

A **wallet** is an object or a software that contains private keys and allows the user to sign them.
An **account** is, on Ethereum, a particular address with an associated private key.

Most **wallets**, like MetaMask, can manage several **accounts**, often stemming from the same cryptographic **seed**. However, please be aware that some software use interchangeably accounts and wallets.

### Notions

- [ethers : connecting to MetaMask](https://docs.ethers.io/v5/getting-started/#getting-started--connecting)
- [MetaMask : getting started ](https://docs.metamask.io/guide/getting-started.html)

### Relevance

We use a common wallet.

---

## Skills, Tech Stack & Concepts

- **Focus and concepts:** provider injection, user authorization and account/network changes, smart contract interfaces, testing and security.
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

**Navigation:** [↑ Quest 4](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
