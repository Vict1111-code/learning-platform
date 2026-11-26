## multiplayer_fps

### Instructions

Write your own version of the game [maze wars](https://www.youtube.com/watch?v=5V5X5SbSjns). You should recreate all the elements of the game, but you have freedom to implement the user interface.

### Objectives

#### User Interface

The game should present a specific User Interface, in which the minimum requirements are:

- A mini map where the player can see his own position and the whole "game world".
- The graphics of the game (walls and other players) should be similar to the original game (see [maze_wars](https://www.youtube.com/watch?v=5V5X5SbSjns) for more details)
- Finally you have to display the frame rate of the game on the screen.

#### Architecture

- Implement a client-server architecture where clients connect to a central server to play the game.
- Your implementation should allow one client and the server to run on the same machine, with other clients connecting from different machines.
- Use the UDP protocol to enable the communication between the clients and the server.
- The game should have at least 3 levels with increasing difficulty (with difficulty we mean, making the maze harder, with more dead ends).

You will have to develop the game server and also a client application:

- The server must accept as many connections as possible (the minimum should be 10).
- When the client is initialized, the game should ask for:
  - The IP address of the server, allowing the client application to connect to any server.
  - A username for identification.

After providing the above information, the game should start and open the graphical interface, allowing the player to join and start playing the game.

Example:
Assuming that you can connect to a server in the same computer.

```console
$ cargo run
Enter IP Address: 198.1.1.34:34254
Enter Name: name
Starting...
$
```

#### Performance

The game should always have a frame rate above 50 fps (frames per second).

### Bonus

As bonus for this project here are some ideas:

- Implement a level editor to allow players to create their own mazes.
- Implement an algorithm that generates automatically new mazes.
- Implement A.I. players to allow playing the game without having to wait for more people to join to the server.
- For the basic implementation you can initialize the game from the command line. As a bonus you can implement the initialization of the game as part of the graphical interface and save a history of the hosts with an alias so it's easier to reconnect to known servers.

This project will help you learn about:

- GUI applications
- Game mechanics
- [UDP protocol](https://searchnetworking.techtarget.com/definition/UDP-User-Datagram-Protocol)

---

## Reconstruction learning guide

> Editorial supplement: source instructions and [original peer audit](./audit/README.md) above are preserved unchanged. These notes are not a reference solution.

### Prerequisites

Rust ownership, networking sockets and error handling, basic UDP datagrams, game loops, 2-D/3-D coordinate transforms, keyboard input, rendering and testing. `localhost` is a useful **conceptual** networking precursor, but its TCP/HTTP server implementation is not a mandatory dependency of this UDP game.

### Skills, Tech Stack & Concepts

Authoritative server/client responsibilities, UDP socket addressing and datagram size, join/identity handshake, simulation ticks, sequence numbers, unreliable/out-of-order packet handling, player synchronization, input validation, timeouts/disconnects, frame pacing and profiling, maze data structures and three progressively harder levels. The original source requires UDP, not TCP or WebSockets.

### Suggested implementation milestones

1. Implement server and client executables/configuration; ask for server IP:port and username before launching the client graphical interface.
2. Create a UDP message protocol for joins, movement updates and lifecycle events; validate client input and handle duplicates/out-of-order datagrams and timeouts.
3. Build at least **three increasingly difficult mazes**, a player camera view, a whole-world minimap with live position and an FPS counter.
4. Test ten or more simultaneous clients, local client-plus-server and remote client connections; keep world state coherent even when packets are lost or reordered.
5. Profile rendering and network/simulation update loops and verify **strictly greater than 50 FPS** in the conditions defined by the original audit; run an extended multiplayer session.

### Independent test matrix

- [ ] Compile server and client without warnings; confirm server IP and username prompts, UDP joining and GUI start.
- [ ] Check wall/player visual style against the historical Maze Wars reference, minimap coverage, position/camera updates and visible FPS.
- [ ] Exercise three distinct difficulty levels and at least ten concurrent clients; test local server+client and a remote machine where available. The audit also permits multiple localhost clients when cross-machine networking is disallowed.
- [ ] Conduct a **three-minute** multiplayer run and measure FPS exceeding 50, input responsiveness and state consistency.
- [ ] Inject packet loss, reordering, duplicate packets, malformed payloads and disconnect/rejoin events as additional robustness checks; these are editorial quality tests rather than expressly listed source audit requirements.

### Source and dependency caveats

The source requires a central client-server architecture **using UDP**. A TCP-only substitution would fail the stated protocol requirement. The historical game video is a visual reference, not source code to reproduce. AI bots, automatic maze generation, maze editor and saved-host history are explicitly bonus features.

### Learning Resources

- [Rust UDP sockets](https://doc.rust-lang.org/std/net/struct.UdpSocket.html)
- [RFC 768 — UDP](https://www.rfc-editor.org/rfc/rfc768)
- [Game Programming Patterns — Game Loop](https://gameprogrammingpatterns.com/game-loop.html)
- [Rust Instant for frame timing](https://doc.rust-lang.org/std/time/struct.Instant.html)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Architecture Rust projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
