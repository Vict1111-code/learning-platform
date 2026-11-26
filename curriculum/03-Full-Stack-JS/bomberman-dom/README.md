## bomberman-dom

You certainly know [bomberman](https://en.wikipedia.org/wiki/Bomberman) right? Good good. You will make it. Relax, is not that hard, it is only a multiplayer version of it. Ah and forgot to mention that you will need to do it using the framework you created a while ago. Let me explain.

### Objectives

For this project you have to create a bomberman alike game, where multiple players can join in and battle until one of them is the last man standing.

### Instructions

In the beginning there are 4 players, and only one came out alive. Each player will have to start in the different corners of the map and only one will be victorious.

You will have to follow more or less the same principles of [make-your-game](../make-your-game/README.md) project. But we will refresh one of the concepts you will have to respect and deal with:

- [**Performance**](../good-practices/README.md), is one of the most important aspects while developing a game, so let's respect it.\
   Just like make-your-game you will have to respect the policy of:

  - Running the game at least at **60fps** at all time
  - No frame drops
  - Proper use of [**`requestAnimationFrame`**](https://developer.mozilla.org/en-US/docs/Web/API/window/requestAnimationFrame)
  - Measuring performance to know if your code is fast

You must not use canvas, neither [Web-GL](https://get.webgl.org/) nor another framework. For this project you will use the framework you did on the [mini-framework](../mini-framework/) project.

You will also have to make a chat that enables the different players to talk to each other. You will have to use [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API). This chat **can be considered as a "Hello World" of the multiplayer feature** for the **bomberman-dom**.

#### Game Mechanics

1. Players

   1. Nº of players: 2 - 4
   2. Each player must have 3 lives. Then you are out!!

2. Map

   1. The map should be fixed so that every player sees the whole map.
   2. There will be two types of blocks, the ones that can be destroyed (blocks) and the ones that can not (walls).
      1. The walls will always be placed in the same place, while the blocks are meant to be generated randomly on the map. Tip: the optional project [different maps](../make-your-game/different-maps/README.md) can be useful for this part.
      2. In the starting positions the players need to be able to survive. For example: if the players place a bomb, they will need to have space to avoid the bomb explosion.
   3. The players should be placed in the corners as their starting positions.

3. Power ups (each time a player destroys a block, a random power up may or may not appear):

   1. Bombs: Increases the amount of bombs dropped at a time by 1;
   2. Flames: Increases explosion range from the bomb in four directions by 1 block;
   3. Speed: Increases movement speed;

When the user opens the game, he/she should be presented to a page where he/she should enter a **nickname** to differentiate users. After selecting a nickname the user should be presented to a waiting page with a **player counter** that ends at 4. Once a user joins, the player counter will increment by 1.

If there are more than 2 players in the counter and it does not reach 4 players before 20 seconds, a 10 second timer starts, to players get ready to start the game.\
If there are 4 players in the counter before 20 seconds, the 10 seconds timer starts and the game starts.

#### Bonus

Although this bomberman already is super cool, it can be always better. Here are some ideas you can implement into the game to make it super awesomely cool:

- **Solo + Co-Op mode**: You are supposed to develop an AI to play against the players. So once the AI is defeated all players involved win.
- **More power ups**:
  - _Bomb Push_: Ability to throw a bomb after it has been placed;
  - _Bomb Pass_: Ability to pass through bombs;
  - _Block Pass_: Ability to pass through blocks (not walls);
  - _Detonator_: Ability to choose when a bomb will explode on a key press;
  - _1 Up_: Gives the player an extra life;
- **Release power ups after death**: When a player dies it drops one of it's power ups. If the player had no power ups, it drops a random power up.
- **Team mode**: Make games with 2v2 (two players versus two players).
- **After death interaction**: When a player dies, they can reappear as a ghost. If a ghost touches another player they come back to life. If a ghost is caught in a bomb explosion, the player controlling the ghost dies permanently.

This project will help you learn about:

- [`requestAnimationFrame`](https://developer.mozilla.org/en-US/docs/Web/API/window/requestAnimationFrame)
- [Event loop](https://developer.mozilla.org/en-US/docs/Web/JavaScript/EventLoop)
- FPS
- [Animation performance and frame rate](https://developer.mozilla.org/en-US/docs/Web/Performance/Animation_performance_and_frame_rate)
- webSockets
- Synchronization
- Developer Tools
  - [Firefox](https://developer.mozilla.org/en-US/docs/Learn/Common_questions/What_are_browser_developer_tools)
  - [Chrome](https://developers.google.com/web/tools/chrome-devtools)

---

## Reconstruction learning guide

> Editorial learning and test supplement only. The official specification above and [canonical peer audit](./audit/README.md) remain unchanged; this is not the runnable game or a grading override.

### Prerequisites

Complete [Mini Framework](../mini-framework/README.md), whose framework is an **explicit required dependency**, plus [Make Your Game](../make-your-game/README.md) for DOM-rendered game loops and performance. Understand WebSockets, client/server synchronization, keyboard controls, tile grids, collisions, timers and game state. [Different Maps](../make-your-game/different-maps/README.md) is useful **optional** preparation, not an enforced requirement.

### Skills, Tech Stack & Concepts

- **Required implementation:** Multiplayer Bomberman-like DOM game using **your own Mini Framework**. No Canvas, WebGL or alternative frontend framework; use `requestAnimationFrame`, measure rendering and aim for the original **at-least-60-FPS** objective.
- **Player experience:** Nickname entry, waiting-room player counter, real-time WebSocket chat and synchronized matches with **2–4 players**. Players start at different map corners with three lives each; last surviving player wins.
- **Game mechanics:** Fixed shared map visible to every player, immovable walls, randomly generated destructible blocks, safe starting space, movable characters, bombs and explosions affecting nearby players and blocks. Three mandatory random power-up types: **extra simultaneous bombs, longer flames, increased movement speed**.
- **Lobby timings:** For two or three waiting players, at 20 seconds start the **10-second countdown**; on the fourth player's arrival, start the countdown immediately. The source says “more than 2 players” in one sentence, but the original audit tests the two-player case—this discrepancy must be called out, not concealed.

### Suggested implementation milestones

1. Validate the custom framework's DOM, state and event APIs under animation and multiplayer load; implement a stable `requestAnimationFrame` loop and tile-grid renderer with no Canvas/WebGL.
2. Implement nickname entry, a WebSocket-connected waiting room, accurate 2–4 player count and the separate two/three-player timeout versus four-player immediate countdown pathways.
3. Build authoritative game state and a fixed shared map; generate destructible blocks without trapping players at their starting corners. Model bomb placement, explosion reach, indestructible walls, destructible blocks and three lives.
4. Synchronize movement, bomb state, damage, player elimination and match victory between browsers; enforce state transitions once to prevent double damage or conflicting winners.
5. Add the three source-required power-up types and a real-time lobby/chat room; preserve state through normal network jitter and handle a disconnect coherently.
6. Profile paint/layers and frame times under multiple active players; run the [original peer audit](./audit/README.md) including two-browser lobby timing and four-browser start behavior.

### Independent test matrix

- [ ] Only the learner-built Mini Framework is used; no Canvas/WebGL or competing framework. `requestAnimationFrame` runs with measured smoothness targeting 60 FPS.
- [ ] Every browser begins with nickname entry, then the lobby shows an incrementing counter and functional two-way WebSocket chat.
- [ ] **Two players** still waiting at 20 seconds receive a 10-second countdown per original audit; four players trigger the countdown on the fourth arrival. Test a third player arriving during the timer and late joins.
- [ ] Each of 2–4 players spawns at a different viable corner, sees the same fixed map and can move and place bombs.
- [ ] Standing in an explosion decreases the player's three lives by one; three losses eliminate them; explosions also damage other players and remove destructible blocks without removing permanent walls.
- [ ] Destroyed blocks can reveal the **three mandatory** power-up types. Test each effect, map boundaries, blast blocking and player death.
- [ ] A match ends with only one surviving player, consistently recognized across all clients; chat remains real-time in the lobby.
- [ ] Browser DevTools confirms limited frame drops, paint and layer work. Co-op AI, extra power-ups, team mode and ghost mechanics remain **bonuses**, not required criteria.

### Source and dependency caveats

**Lobby count discrepancy:** The source narrative describes a countdown when there are “more than 2 players” after 20 seconds, but the original audit **explicitly tests two users** waiting 20 seconds followed by a 10-second countdown. Follow the audit's two-player acceptance case unless the current assessors specify otherwise, while preserving the official wording unchanged above. The spec also says 2–4 players in the mechanics section.

The original `../good-practices/README.md` relative link does not resolve after reconstruction; use [official 01edu Good Practices](https://public.01-edu.org/subjects/good-practices/) without editing the source text. The [original Mini Framework](../mini-framework/README.md) is **required**, whereas Different Maps is only suggested. All extra gameplay modes and additional power-ups remain bonuses.

### Learning Resources

- [MDN requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)
- [MDN WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [MDN animation performance](https://developer.mozilla.org/en-US/docs/Web/Performance/Animation_performance_and_frame_rate)
- [MDN CSS transform](https://developer.mozilla.org/en-US/docs/Web/CSS/transform)
- [MDN keyboard events](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Full Stack JS projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
