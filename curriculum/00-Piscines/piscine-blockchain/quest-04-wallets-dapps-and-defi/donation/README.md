## Donation

We will use a new wallet to send t donation

### Instructions

Create a web page, `donation.html` that loads an ethereum library and connects to a local `http://localhost:8545`.

When loaded, the page generates a random wallet. The page should display the address of the wallet inside an element with id `address` and the balance of this address inside an element with id `balance`.

Additionally, the page contains:

- an input field (id:`amount`)
- a button (id:`donate`)

Pressing this button should send the amount inputted to the address `0x837F324FF70AD9AE4B71084c941c23dDF8371d60`.

```html
<input type="number" id="amount" /> <button id="donate">Donate</button>
```

### Hint

You will need to send ETH from the default accounts of the node to your random wallet.

### Notions

- [ethers : wallet](https://docs.ethers.io/v5/api/signer/#Wallet)
- [web3 : accounts](https://web3js.readthedocs.io/en/v1.3.4/web3-eth-accounts.html)

---

## Skills, Tech Stack & Concepts

- **Focus and concepts:** on-chain donation flows and events, smart contract interfaces, testing and security.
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
