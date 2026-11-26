## Organised Festival

In order for your festival to be properly managed, you need to define an organizer. The organizer will be the only user to have the right to modify certain properties. By default, you will define the organizer as the contract's deployer.

### Instructions

- Create a new Smart contract `OrganizedFestival`.
- Add a `constructor` function that takes as parameter a `uint` to represent the date of the festival and a `string` to register its place (Like in `TimeAndPlace`).
- Add functions `getStartTime` and `getPlace` that retrieve the starting time and place.
- Add functions `updateStartTime` and `updatePlace` that update the corresponding value only if the caller of the function is the organizer (which should be the original deployer of the Smart Contract).

### Hint

The constructor function might save the address of the deployer of the contract in an internal variable

### Notions

- [solidity docs: control structures](https://docs.soliditylang.org/en/v0.8.4/control-structures.html)
- [solidity docs: Transaction properties](https://docs.soliditylang.org/en/v0.8.4/units-and-global-variables.html)

---

## Skills, Tech Stack & Concepts

- **Focus and concepts:** multi-contract or event workflow organization, correctness, safe state changes and boundary testing.
- **Tech stack:** Blockchain client, smart contract or shell tooling specified in the original exercise.
- **Prerequisites:** Accounts, transactions, cryptographic verification and smart contract fundamentals where applicable.
- **Learning outcomes:** Explain the given domain rules, create the required behavior, validate success and failure paths, and justify any security assumptions under the original audit criteria.
- **Estimated difficulty:** Intermediate–Advanced, provisional pending complete audit review.

## Curated Learning Resources

- [Ethereum development documentation](https://ethereum.org/en/developers/docs/)
- [Solidity language reference](https://docs.soliditylang.org/en/latest/)
- [OWASP Smart Contract Security](https://scs.owasp.org/)

Original task requirements and resource links above are preserved.

---

**Navigation:** [↑ Quest 6](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
