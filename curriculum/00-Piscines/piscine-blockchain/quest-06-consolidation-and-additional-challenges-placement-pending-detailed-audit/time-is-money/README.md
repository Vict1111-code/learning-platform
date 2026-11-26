## Time is Money

We organize a bit of yield management. Tickets are now 0.01 ether if they are bought up to 10 days before the start of the festival and 0.1 afterward.

Also, in order for payments to go orderly, we decide that artists can get payed only 3 days after the festival. Also, 10 days after the end of the festival, the organizer can get the reminder of the benefits.

### Instructions

- Create a Smart Contract `TimeIsMoney` that takes a uint as a parameter for its `constructor()` function that represents the date of the festival.
- Add a function `buyTicket()` that allows to buy one ticket for a minimum price of 0.01 ethers 10 days before its start, and 0.1 afterward.
- A function `ticketsOf()` that returns the number of tickets owned by that particular address.
- Add a function `addPayedArtist()` that takes as parameters a string and an address to register an artist to the festival.
- Add a function `getPayed()` that allows an artist registered with the function above to receive 1 Ether, three days after the start of the festival.
- Add a function `getBenefits()` that can be triggered only by the organizer 10 days after the start of the festival. It receives the remainder of money from the festival.

### Notions

- [unix time](https://en.wikipedia.org/wiki/Unix_time)
- [solidity docs](https://docs.soliditylang.org/)

---

## Skills, Tech Stack & Concepts

- **Focus and concepts:** time-dependent financial conditions and arithmetic, correctness, safe state changes and boundary testing.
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
