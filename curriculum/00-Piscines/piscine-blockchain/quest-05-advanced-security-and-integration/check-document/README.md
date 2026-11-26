## Check Document

### Instructions

Write a node script that exports the function `checkDocument()` that :

- takes as parameter a transaction id and a string
- connects to a local node (`http://localhost:8545`)
- returns the date, as a unix timestamp, that the document was added to the blockchain if the transaction id and the string match and returns 0 otherwise

```js
function checkDocument(text, txID) {
  //...
}
module.exports = checkDocument
```

### Usage

```js
checkDocument(
  'Hello world!',
  '0x49c8803ea126179502d59707dbcd9e9de15f5d441920936e9ec6fd78dd6468d8',
)
// Expected :
//1611104541
```

### Notions

- [ethers provider](https://docs.ethers.io/v5/api/providers/provider/#Provider--transaction-methods)

---

## Skills, Tech Stack & Concepts

- **Focus and concepts:** document integrity, hashing and verification, smart contract interfaces, testing and security.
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

**Navigation:** [↑ Quest 5](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
