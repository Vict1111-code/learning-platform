## history

### Objectives

You must follow the same [principles](../README.md) as in the first subject.

For this project you must create a **story mode**, a mode in a computer game in which the player plays through a story.

Take for instance **Super Mario** where a story is being told in which the main character tries to save the princess.
With some creativity even [Brick Breaker/ Arkanoid](https://en.wikipedia.org/wiki/Arkanoid) can be done with a story mode.

### Instructions

A story must have some kind of logic and evolution, you must not simply write something on a board and it is done, no!

The story must have at least:

- an introduction, the context and beginning of the story (should be shown before starting the game)
- a development, the story reaches a waypoint (should be shown when you hit a specific score while playing)
- a conclusion, the end of the story (should be shown when the game ends, either with a loss or a victory)

This project will help you learn about:

- Game story mode

---

## Reconstruction learning guide

> Editorial supplement: original instructions and [peer audit](./audit/README.md) above remain unchanged; this is not a graded reference solution.

### Prerequisites

[Make Your Game](../README.md), JavaScript state machines, score/lives and gameplay events, DOM overlays, keyboard controls and `requestAnimationFrame`.

### Skills, Tech Stack & Concepts

Narrative state progression, event-driven story beats, finite-state transitions, score threshold triggers, intro/outro dialogs, accessible UI and preservation of smooth gameplay.

### Suggested implementation milestones

1. Plan three logically connected story beats: **introduction shown before gameplay**, **development at a specific in-game score**, and **conclusion on game end**, whether win or loss.
2. Implement a story state machine independent of the renderer and scoring logic; trigger development when the score **meets or exceeds** its threshold, including when a single event awards multiple points.
3. Build DOM-based story overlays and resume gameplay safely without creating duplicate animation loops or breaking keyboard focus.
4. Reset all story flags when the game restarts; optionally provide distinct endings for victory and defeat (**bonus only**).
5. Run the [original peer audit](./audit/README.md) with a real playthrough and browser performance measurements.

### Independent test matrix

- [ ] The introduction appears before the player begins the game.
- [ ] A genuine in-game score event triggers the development scene on reaching or exceeding the configured milestone, only once as intended.
- [ ] Both win and loss routes show a conclusion; differing conclusions are optional bonuses, not mandatory.
- [ ] Restart makes the three story stages possible again and does not retain stale state.
- [ ] Gameplay still avoids frontend frameworks and Canvas and honors the original 60-FPS objective; assess frame drops, unnecessary paints and excessive layers in DevTools.

### Source and dependency caveats

The source requires a story that **evolves through gameplay**, not merely three static slides. The original audit tests the introduction, score-triggered development and conclusion; it treats separate win/loss endings as a bonus. Different Maps and Score Handling are sibling extensions, not prerequisites.

### Learning Resources

- [MDN JavaScript events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events)
- [MDN DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)
- [MDN requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)
- [MDN animation performance](https://developer.mozilla.org/en-US/docs/Web/Performance/Animation_performance_and_frame_rate)
- [Original peer audit](./audit/README.md)
