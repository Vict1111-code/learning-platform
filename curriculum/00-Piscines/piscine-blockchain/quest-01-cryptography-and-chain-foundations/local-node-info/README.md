## Local Node Info

To get started, we will create a simple web page that displays basic information from our local node.

### Instructions

Create a web page called `localNodeInfo.html` that does the following:

1. Loads an Ethereum library, such as `ethers.js` or `web3.js`.
2. Connects to a local Ethereum node at `http://localhost:8545`.
3. Displays the following information on the page:

- The ID of the current network in an element with `chainId` as `id`.
- The number of blocks in the chain in an element with `blockNumber` as `id`.

![image](network-infos.png)

### Hint

🚫 Please be aware that the test environment restricts internet access for security reasons. Therefore, you need to download the library and import it locally.

🎨 Automated tests only check for the content of elements with specific IDs; the rest of the design is up to you.

🎁 Here is a minimal example structure for the HTML file:

```HTML
<!DOCTYPE html>
<body>
  <span id="chainId"></span>
  <span id="blockNumber"></span>

  <script src="./XXX"></script>
  <script type="module">
    // Your code
  </script>
</body>
</html>
```

### Notions

- [ethers Provider transaction-methods](https://docs.ethers.io/v5/api/providers/provider/#Provider--network-methods)
- [web3 providers](https://docs.web3js.org/guides/web3_providers_guide/)

---

## Skills, Tech Stack & Concepts

- **Original exercise focus:** Local Node Info To get started, we will create a simple web page that displays basic information from our local node. Instructions Create a web page called localNodeInfo.html that does the following: 1. Loads an Ethereum librar
- **Concepts:** node RPC information, chain state and network identification.
- **Tech stack:** Blockchain client/CLI, relevant cryptography or Web3 tooling specified by the exercise; Git and shell.
- **Prerequisites:** Command-line literacy, binary/hexadecimal encodings and basic cryptographic concepts; complete earlier quest exercises as appropriate.
- **Expected outcomes:** Follow source constraints, implement or demonstrate the required functionality, and explain correctness and security assumptions against the supplied audit criteria.
- **Difficulty:** Foundation–Intermediate (provisional).

## Curated Learning Resources

- [Task-specific primary reference](https://ethereum.org/en/developers/docs/nodes-and-clients/)
- [Ethereum developer documentation](https://ethereum.org/en/developers/docs/)
- [Solidity documentation](https://docs.soliditylang.org/)

Original task links and references are retained above.

---

**Navigation:** [↑ Quest 1](../README.md) · [Blockchain Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
