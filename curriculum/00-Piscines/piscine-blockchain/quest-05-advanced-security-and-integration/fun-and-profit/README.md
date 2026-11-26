## Fun and Profit

The Festival is going well. Attendees are entering by redeeming tickets and enjoying it. It is now time for the organizer to cash out the benefits.

You will use a Smart Contract to send the benefits in ETH to the organizer.

### Instructions

- Create a new Smart Contract `FunAndProfit` that implements the functions `buyTicket()` and `ticketsOf()` from the prior exercise.
- Add a function `redeemTicket()` that allows an attendee to give return one ticket. The function should fail (revert) if the attendee does not own any ticket.
- Add a function `getBenefits()` that sends all the benefits from the Festival to the organizer.

### Notions

- [unix time](https://en.wikipedia.org/wiki/Unix_time)
- [solidity docs](https://docs.soliditylang.org/)

---

## Skills, Tech Stack & Concepts

- **Focus and concepts:** application economics, transaction processing and safety, correctness, safe state changes and boundary testing.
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

**Navigation:** [↑ Quest 5](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
