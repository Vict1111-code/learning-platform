## scoreboard

### Objectives

You must follow the same [principles](../README.md) as the first subject.

For this project you must implement:

- **Scoreboard**
- **Go API service** that allows saving the data from the game in JSON format
  - The API should accept POST and GET requests from the client side for the scoreboard data

### Instructions

Just like with the first subject you must respect performance.

In order to tell scores apart the player's name should be requested before submitting the score after the game has ended.

After every game, whether the player wins or loses, a scoreboard should be shown with the five highest scores.

For each score, the scoreboard must display **position**, **name**, **score**, **time** in minutes. Scores must be paginated. For the submitted score, the position percentile must be displayed.

For example:

```console
Congrats O.J, you are in the top 6%, on the 2nd position.

Rank| Name | Score  | time
---------------------------
1st | Kave | 233254 | 12:01
2nd | A.J. | 222555 | 03:00
3rd | O.J. | 14356  | 05:40
4th | -.-  | 13663  | 02:34
5th | iris | 2354   | 00:40

     <- Page 1/50 ->
```

The scores should be displayed in descending order, so that the player with the most points appears on the first place.

You will have to create a **go API service**, where you can load the data (POST), and request it (GET). This service will store the information of each play (name, score, and time) in JSON format and return all the information when requested.
The data can be organized in JSON as you wish.

Here is an example:

```json
[
  {
    "name": "O.j.",
    "Rank": 3,
    "Score": 14356,
    "time": "05:40"
  },
  {
    "name": "Kave",
    "Rank": 1,
    "Score": 233254,
    "time": "12:01"
  },
  ....
]
```

### Allowed Packages

- Only the [standard Go](https://golang.org/pkg/) packages are allowed.

This project will help you learn about:

- Creating and using an API
  - POST requests
  - GET requests
- JSON
- Sorting algorithms

---

## Reconstruction learning guide

> Editorial supplement: original instructions and [peer audit](./audit/README.md) above are preserved verbatim. This is not an official reference solution.

### Prerequisites

[Make Your Game](../README.md), browser `fetch`, JSON, sorting/ranking/pagination, form validation and Go `net/http`, `encoding/json`, `sort` and file I/O.

### Skills, Tech Stack & Concepts

- **Mandatory stack:** Plain HTML/CSS/JavaScript game UI **and a Go HTTP service**. The subject's allowed-packages clause explicitly limits the Go service to **standard-library packages**.
- **Protocol:** POST completed game records (player name, score, elapsed time) as JSON, and GET stored scores. Handle malformed requests, status codes and storage errors.
- **Scoreboard:** After **every game**, won or lost, ask the player for a name, submit the result and display the five highest scores. Show position, name, score and elapsed time in minutes; implement descending score ranking, pagination and the submitting player's position percentile.

### Suggested implementation milestones

1. Design score records and validation rules for names, scores and elapsed times, with documented persistence and tie-breaking behavior.
2. Implement Go `net/http` GET/POST handlers and JSON marshaling/unmarshaling using **standard-library-only** imports.
3. Store and retrieve scores durably, sort descending and implement stable ranks and five-entry pages. Decide and document how ties and percentile ranks are computed.
4. Integrate name entry and the leaderboard into both victory and defeat paths without blocking the existing DOM game loop.
5. Test the API using an independent HTTP client and run the [original peer audit](./audit/README.md), including game frame-rate checks.

### Independent test matrix

- [ ] POST a valid JSON game record; GET reproduces the exact name, score and time; reject invalid JSON, missing names and invalid values.
- [ ] Both win and loss request the player's name and show the updated scoreboard.
- [ ] Display position, name, score **and time in minutes**; validate correct descending sorting, top five, page navigation and last partial page.
- [ ] Confirm the submitted player's ranking **percentile**, including ties and large datasets, with a documented calculation.
- [ ] Verify server restart behavior, empty leaderboard, duplicate scores and concurrent submissions according to the selected storage design.
- [ ] Use only Go standard-library imports; maintain the base DOM game's `requestAnimationFrame` and 60-FPS objective.

### Source and dependency caveats

**Source-versus-audit discrepancy:** The subject says **only standard Go packages are allowed**, whereas the peer audit references **standard packages and Gorilla**. Apply the **stricter subject rule** unless a current authorized assessor explicitly clarifies; Gorilla is not a requirement. The illustrative JSON block contains `....` (invalid JSON), and the sample percentile text should not be treated as a formal ranking formula. Document an unambiguous formula and test ties.

Although this folder belongs to the JavaScript Full Stack track, the actual source **mandates a Go backend**; replacing it with Node.js would change the contract. Different Maps and History are optional sibling extensions, not mandatory prerequisites.

### Learning Resources

- [Go net/http](https://pkg.go.dev/net/http)
- [Go encoding/json](https://pkg.go.dev/encoding/json)
- [Go sort](https://pkg.go.dev/sort)
- [MDN Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [MDN HTTP methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)
- [Original peer audit](./audit/README.md)
