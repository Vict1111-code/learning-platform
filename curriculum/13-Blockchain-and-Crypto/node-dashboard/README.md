## A network dashboard and benchmarking tool

Blockchain nodes participate in a common peer-to-peer network retrieving information, executing and validating transactions and blocks. However, software clients differ in their functionalities and resource consumption. The purpose of this project is to create a tool, `benchy` that can launch, monitor and benchmark Ethereum networks.

### launch-network

At first, we will focus on deploying a private Ethereum network while monitoring the nodes. The nodes can be launched directly or within containers.

- The network should consist of five nodes named Alice, Bob, Cassandra, Driss, and Elena. The first three are validating nodes. Each node has a corresponding Ethereum address.
- Two different clients must be used, for instance, Geth and Nethermind
- The consensus mechanism must be clique.

The network should be launched with the command `benchy launch-network`. The nodes should be launched in the background and the command should return immediately.

### Infos

Using the `infos` command, Benchy should display information on each node, in the terminal or in a webpage. The information must include:

- Their latest block
- Their list of connected peers
- The number of transactions in their mempool
- Their current CPU and memory consumption (Hint: the outputs of commands such as `docker stats` or `ps` can be used)
- Their corresponding Ethereum address and its balance.

### Scenario

To analyze our network, we need to simulate some transactions. Benchy should propose the following scenarios available with the command `benchy scenario X`. Each scenario must provide feedback on its execution, including updated balances after transfers.

- Initialize the network by letting it run for a few minutes. Validating nodes must have Eth available as reward or part of the initial configuration.
- Alice sends every 10 seconds 0.1 ETH to Bob
- Cassandra deploys an ERC20 smart contract with 3000 tokens BY, and gives 1000 to Driss and 1000 to Elena.
- Cassandra tries to send 1 ETH to Driss and immediately tries to cancel it by sending a transaction with a higher fee to send it to Elena.

### temporary-failure

To study our network further, benchy can disrupt the current network by randomly stopping one node of the network. The command “temporary-failure X” stops the node X for 40 seconds and puts it back online.

### Optional

- _an option `-u [time] runs any command continuously each ‘time’ in seconds, 60 by default._
- _Add the possibility to connect one node to a testnet network _
  - _Infos displays information only about this node_
  - _`Scenario` runs the same scenarios on different addresses_

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

The [Blockchain Piscine](../../00-Piscines/piscine-blockchain/QUESTS.md) plus comfort with Docker and a CLI language. First project in the track — it builds the private network the later ones reuse.

### Skills, Tech Stack & Concepts

**Running and benchmarking an Ethereum network**: a `benchy` CLI that launches a five-node private network (Alice, Bob, Cassandra, Driss, Elena — the first three validating) across **two different clients** (e.g. Geth and Nethermind) under **clique** proof-of-authority consensus. You then instrument it: latest block, peer lists, mempool depth, per-node CPU/memory (via `docker stats`/`ps`), addresses and balances; scripted transaction scenarios; and fault injection.

### Suggested implementation milestones

1. Write node configs and a clique genesis; launch 5 nodes in the background so `launch-network` returns immediately.
2. Implement `infos`: latest block, peers, mempool count, CPU/memory, address and balance per node.
3. Implement the scenarios, including the ERC20 (3000 BY) deploy and distribution.
4. Implement the fee-replacement scenario (same-nonce transaction with a higher fee) and report the outcome.
5. Implement `temporary-failure X` (stop node X for 40s, then restore) and observe re-sync.

### Independent test matrix

- [ ] Five nodes run with two distinct clients under clique; three are validators.
- [ ] `launch-network` returns immediately with nodes running in the background.
- [ ] `infos` reports all required fields for every node.
- [ ] Each scenario reports feedback including updated balances.
- [ ] `temporary-failure` stops and restores a node, and the network recovers.

### Source and dependency caveats

The 'cancel' scenario is a **same-nonce fee replacement**, not a true cancellation — whether the original or the replacement lands is a race, so report what actually happened rather than assuming. Validators need ETH from the genesis allocation or block rewards before transfers work. Pin your client versions: Geth and Nethermind flags change between releases. Everything here runs on a **local or private test network**. Never point these projects at mainnet or use real funds, and never commit seed phrases, keyfiles or private keys — test mnemonics printed by local nodes are public by design and must stay in throwaway wallets.

### Learning Resources

- [Ethereum development documentation](https://ethereum.org/en/developers/docs/)
- [Clique PoA (EIP-225)](https://eips.ethereum.org/EIPS/eip-225)
- [Nethermind documentation](https://docs.nethermind.io/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Blockchain and Crypto projects](../INDEX.md) · [Curriculum map](../../README.md)
