## Usable Token

### Instructions

- Complete the following Smart Contract named `UsableToken`
- Like `MinimalToken`, its constructor takes as parameter an amount that is
  given initially to the deployer account.
- Create a function `transfer(address, uint)` that allows the owner to transfer
  a certain amount of tokens to the specified address.
- Create a function `approve(address, uint)` that allows the owner of the token
  to approve a spender to spend a certain amount of tokens.
- The `allowance` states should keep track of the amount of tokens that a
  spender can spend on behalf of the owner.

```js
contract UsableToken {
    ... public accounts;
    ... public allowance;

    constructor(uint256 initialNumber) {
        ...
    }

    function transfer(address to, uint256 amount) public {
        ...
    }

    function approve(address spender, uint256 amount) public {
        ...
    }

    function transferFrom(address from, address to, uint256 amount) public {
    }
}
```

### Notions

- [solidity docs](https://docs.soliditylang.org/)
- [learn X in Y](https://learnxinyminutes.com/docs/solidity/)
- [Remix IDE](https://remix.ethereum.org)
- [hardhat](https://hardhat.org)

---

## Skills, Tech Stack & Concepts

- **Focus and concepts:** token implementation and client interactions, smart contract interfaces, testing and security.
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
