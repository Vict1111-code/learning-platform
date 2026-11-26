## Payment Channel

To overcome the scalability problem, two types of solutions have been devised. On the one hand the state and payment channels (_payment channels \_and state channels_) and on the other hand the secondary chains (_sidechains)_ whose units of value are guaranteed by the main network.

Bitcoin offers a network of payment channels, the _lightning network_. On Ethereum there is Raiden, a network of payment channels, µRaiden a micropayments solution, and Counterfactual, a network of state channels. A state channel allows any state to be exchanged, while a payment channel allows only tokens to be exchanged.

The objective of this project is to implement a tool, \_Thunder, \_allowing the creation, usage and monitoring of payment channels. We expect the project to run using a local Ethereum testnet. You can use any other technology providing the same functionalities and extra care in the script and documentation for an easy deployment by the auditor.

### Overall Functionalities

At the high level, this project consists of two executables.

- **thunderd** is the node that will run and communicate with other nodes and the blockchain
- **thunder-cli **is a command line interface that will instruct the node to open channels, pay, and close channels. It provides wallet functionalities.

Once a node is launched, thunder-cli will allow the user:

- First to load a wallet that will be use to move funds and sign transactions
- Connect to another node to exchange information at the network level
- Open a channel with this node
- Pay the other user using the payment channel
- Close the channel and retrieve the funds

As a first stage, we expect the project to work only for one channel between two nodes, each used by a different user. You can expand and give it more flexibility as a bonus. All operations are done one a dedicated ERC20, THD.

            +---------------------+
            |   Blockchain node   |
            +---------------------+
              /                \
             /                  \ RPC connection
            /                    \
    +------------+           +------------+
    | Thunderd A |--connect--| Thunderd B |
    +------------+           +------------+

### Smart contract

The **PaymentChannel** contract for a channel between two parts A and B contains:

- An enumeration “StateChannel” of the possible states of the channel: EMPTY, ACTIVE, CLOSING, CLOSED
- The following variables

```solidity
address partA;
address partB;
uint amount;
StateChannel state;
uint closingBlock;
uint Nonce ;
uint balanceA;
uint balanceB;
```

The constructor function that takes the payment channel amount and two payment addresses as parameters and updates the smart contract information.

The fund() function which allows parties A and B to finance the contract up to the amount of the channel. The function updates the status of the channel according to the situation.

The pure function message()returns the message that will be transmitted between the parties and signed . This is the hash of the parameters: nonce, balanceA, balanceB.

The closing function(uint \_nonce, uint \_equilibreA, uint \_equilibreB bytes \_signature) closes the payment channel. It updates the status and value of blocClose. The message must have been signed by the other party to the channel.

The withdraw() function allows funds to be withdrawn for A or B once a period of 24 blocks has passed (about six minutes) after closing of the channel.

The challenge() functions allows the user to challenge a closing by providing a message with a more recent nonce, signed by the other party. It then receives the full amount initially locked in the channel.

### Commands

Here is the help menu and the functionalities that should be expected from the command lines. You may slightly augment his menu with functionalities.

```
$ thunderd --help

Thunder version v0..0.1

Usage:  thunderd [options]                     Start Thunder

Options:

  -- help
Print this help message and exit

  -- RPC <IP:Port>
Specify the RPC entry point at which a compatible blockchain is available. Otherwise, default is localhost:8545


  -- port <port>
Specify the port at which this node is available. Default is 2001
```

```
$ thunder-cli --help

Thunder cli version v0.0.1

Usage:  thunder-cli [options]  <command>      Interact with a thunder node and manage a channel

Options:

  -- help
Print this help message and exit

  -- port <port>
       Specify the port at which a thunder node is available (if not default is used)

Commands

infos: display information about the node (available port, connected node, and the state of the channel)
importwallet <"seedphrase">: Import a wallet using a seed phrase
balance: Shows the balance in your main wallet in THD and the amount available in the channel
connect <ip:port>: connect to another thunder node.
openchannel : create a channel to another connected node.
pay <amount> : pay someone using the open channel
closechannel: Request the closing of the channel. It sends to the smart contract the last receipt
withdraw: retrieve the THD locked in a closed channel after the challenge period

```

### Notions

[https://blog.ethereum.org/2014/07/11/toward-a-12-second-block-time/](https://blog.ethereum.org/2014/07/11/toward-a-12-second-block-time/)

[https://www.jeffcoleman.ca/state-channels/](https://www.jeffcoleman.ca/state-channels/)

[https://github.com/vercel/pkg](https://github.com/vercel/pkg)

### Packaging and documentation

The project must include a base documentation to

- install and launch the executables.
- Launch a local ethereum testnet
- Deploy the THD smart contract and attribute 100 THD tokens to an address specified

The executables can be available by any means (docker, npm, executables…) and must be available for the following platforms:

- A Linux AMD64
- A MacOSX ARM64 and AMD64
- A Windows AMD64

### Bonus

- Import wallets using a keyfile
- Provide the command line interface for the challenge function

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

Solidity, cryptographic signatures, and peer-to-peer networking basics. The hardest project in the track — read the whole contract spec before coding.

### Skills, Tech Stack & Concepts

**Layer-2 payment channels**: a `thunderd` node plus `thunder-cli` that open a channel, make off-chain payments and settle on chain, over an ERC20 (THD). The **PaymentChannel** contract implements the state machine (EMPTY/ACTIVE/CLOSING/CLOSED) with `fund()`, a pure `message()` hash of (nonce, balanceA, balanceB), `closing()` verifying the counterparty's signature, `withdraw()` after a 24-block challenge period, and `challenge()` to punish a stale close with a higher-nonce signed message.

### Suggested implementation milestones

1. Deploy the THD ERC20 on a local testnet and fund an address.
2. Write the PaymentChannel contract: state enum, variables, constructor and `fund()`.
3. Implement `message()`, signing, and `closing()` with signature verification.
4. Implement `withdraw()` (24-block delay) and `challenge()` with nonce comparison.
5. Build `thunderd` + `thunder-cli` (infos, importwallet, balance, connect, openchannel, pay, closechannel, withdraw) and package for the four required platforms.

### Independent test matrix

- [ ] Two nodes connect, open a channel and both fund it to the channel amount.
- [ ] `pay` updates off-chain balances with an incrementing nonce and signed receipts.
- [ ] Closing with a stale nonce can be successfully challenged.
- [ ] `withdraw` only succeeds after the 24-block challenge period.
- [ ] Executables build for Linux AMD64, macOS ARM64/AMD64 and Windows AMD64.

### Source and dependency caveats

The security of a channel rests on the **nonce and signature checks** — a `closing()` that accepts an unsigned or self-signed message, or a `challenge()` that does not require a strictly higher nonce, lets one party steal the balance. Scope is one channel between two nodes; more is a bonus. The statement's variable list mixes cases (`Nonce`) and the `closing` parameters appear with French names in places — implement the documented behaviour and note your chosen signatures. Everything here runs on a **local or private test network**. Never point these projects at mainnet or use real funds, and never commit seed phrases, keyfiles or private keys — test mnemonics printed by local nodes are public by design and must stay in throwaway wallets.

### Learning Resources

- [Solidity documentation](https://docs.soliditylang.org/)
- [State channels explained (Jeff Coleman)](https://www.jeffcoleman.ca/state-channels/)
- [ethers.js documentation (signing/verification)](https://docs.ethers.org/v6/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Blockchain and Crypto projects](../INDEX.md) · [Curriculum map](../../README.md)
