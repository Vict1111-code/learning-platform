## make-your-game

With the passing of time and evolution of technology, the human brain has been requesting
more and more stimuli to keep the brain occupied. Boredom happens whenever
people don't receive enough of these stimuli. And you are not receiving enough
of it, so you decide to make **your own game**. And to make it more challenging you decide to use
JavaScript to make it.

Your game will be single player only and you will have to create your
own engine and tools for the game. And as you try to search for all sorts
of information you start to remember all the 60 FPS memes.

![59fps meme](resources/59fps.jpeg)

### Objectives

Here are some of the features you want to implement in your game:

- Game runs at at least **60 FPS** at all times
- No frame drops!
- Proper use of **RequestAnimationFrame**
- It is very hard to predict performances in JS. So measure performances to see if your code is fast. This will be tested!
- Pause menu, that includes:
  - Continue
  - Restart
- A score board that displays the following metrics:
  - **Countdown clock or Timer** that will indicate the amount of time the player has until the game ends or the time that the game has been running
  - **Score** that will display the current score (XP or points)
  - **Lives** that shows the number of lives that the player has left
- The use of layers must be minimal but not zero in order to optimize the rendering performance.

You must not use frameworks or canvas, the game must be implemented using plain JS/DOM and HTML only

### Instructions

Animation must have consistent motion, so in order to have a smooth animation (without interruptions or so-called jank animation) you must achieve the special number, [**60 FPS**](https://www.freecodecamp.org/news/web-animation-performance-fundamentals/). You can see more about performance [here](../good-practices/README.md#game-performance)

In order to play the game the player must only use the keyboard. The controls must be smooth, in other words you should not need to spam a key to take actions in the game. Instead, for example, if a key is kept pressed, the player must continue to do the relevant action. If the key is released the player should stop doing the action.

Basically, motions triggered by a key must not jank or stutter.

For the pause menu you must be able to pause, restart, and continue the game whenever you want to do so. The frames should not drop if paused.

### Pre-Approved List

Your game will have to respect the genre of one of these games listed below. In other words, the main goal of the game has to be similar to one of these:

- [Bomberman](https://en.wikipedia.org/wiki/Super_Bomberman)
- [Flipper/ Pinball](https://en.wikipedia.org/wiki/Pinball)
- [Space Invaders](https://en.wikipedia.org/wiki/Space_Invaders)
- [Donkey Kong](https://en.wikipedia.org/wiki/Donkey_Kong)
- [Brick Breaker/ Arkanoid](https://en.wikipedia.org/wiki/Arkanoid)
- [Pac-Man](https://en.wikipedia.org/wiki/Pac-Man)
- [Super Mario](https://en.wikipedia.org/wiki/Super_Mario)
- [Tetris](https://en.wikipedia.org/wiki/Tetris)
- [Duck Hunt](https://en.wikipedia.org/wiki/Duck_Hunt)

### Dev Tools

We strongly advise you to use Developer Tools available in every browser (can be accessed using hot keys that depend on the browser or from the browser's Tools menu option).

Developer tools that will help the most with developing this project:

- **Page Inspector**: You can view and edit page content and layout.
- **Web Console**: You can see your `console.log`s and interact with the page using JavaScript.
- **Performance Tool**: You can analyze your site's general responsiveness, performance, Javascript and layout performance.

The tool that will help you the most is the Performance Tool. There you can record a sample of your actions on the site and analyze the FPS, check for frame drops, how much time your functions take to execute, and other useful metrics monitoring.

In the developer tools you can also find a Paint Flashing option that will highlight every paint that happens in your page as actions are performed on it.

This project will help you learn about:

- [`requestAnimationFrame`](https://developer.mozilla.org/en-US/docs/Web/API/window/requestAnimationFrame)
- [Event loop](https://developer.mozilla.org/en-US/docs/Web/JavaScript/EventLoop)
- FPS
- DOM
- [Jank/stutter animation](https://addyosmani.com/blog/making-a-site-jank-free/)
  - [Example](https://googlechrome.github.io/devtools-samples/jank/)
- [Transform](https://developer.mozilla.org/en-US/docs/Web/CSS/transform)/ [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- Tasks
  - JavaScript
  - Styles
  - Layout
  - Painting
  - Compositing
- Developer Tools
  - [Firefox](https://developer.mozilla.org/en-US/docs/Learn/Common_questions/What_are_browser_developer_tools)
  - [Chrome](https://developers.google.com/web/tools/chrome-devtools)

---

## Reconstruction learning guide

> Editorial supplement: the original instructions and [peer audit](./audit/README.md) above are retained without changes. This is learning guidance, not a reference solution.

### Prerequisites

JavaScript DOM manipulation, keyboard events, CSS transforms and positioning, timing and game-state modeling, arrays/objects, browser developer tools and performance profiling.

### Skills, Tech Stack & Concepts

- **Required stack:** Plain JavaScript, HTML, DOM and CSS. The base game explicitly forbids **Canvas and frontend frameworks**.
- **Core concepts:** `requestAnimationFrame`, time-step normalization, keydown/keyup pressed-state tracking, game loops, collision/state transitions, browser paints/compositing, score/lives/timer, pause/resume/restart and measurement of dropped frames.
- **Target:** Original objective specifies at least **60 FPS**; the original audit informally asks whether measured FPS is around 50–60 or higher. Preserve this source-versus-audit nuance rather than weakening the project requirement.

### Suggested implementation milestones

1. Choose one of the original preapproved game genres; identify a minimal level, rules, scoring, timer and life-loss model.
2. Build a small explicit game state, keyboard pressed-key map, animation loop and DOM/CSS renderer. Use elapsed time so motion remains consistent across display refresh rates.
3. Add continuous held-key movement and immediate release stopping, scoring, countdown or elapsed time, lives, and pause/continue/restart.
4. Optimize repeated layout/paint work; prefer transform/opacity where appropriate and minimize unnecessary layers. Preserve a reproducible performance measurement protocol.
5. Run the [original peer audit](./audit/README.md), record FPS and dropped-frame traces, and verify the game remains usable without mouse input.

### Independent test matrix

- [ ] Single player; approved genre; DOM and vanilla JS only; no Canvas or framework.
- [ ] Input repeats smoothly on key hold, stops on key release and does not require key-spamming.
- [ ] Pause holds simulation state; continue resumes coherently; restart resets timer, lives and score.
- [ ] Clock, score and lives visibly change with correct events; game handles win/loss and restart without duplicate animation loops.
- [ ] Measure performance with browser DevTools on a clearly identified device/viewport; record frame times, paint and layer activity under normal play and pause. The objective is >=60 FPS without dropped frames; audit's 50–60 wording is a distinct historical assessment observation.

### Source and dependency caveats

The original relative link `../good-practices/README.md#game-performance` is invalid after track reconstruction; keep original wording intact and consult [official 01edu Good Practices](https://public.01-edu.org/subjects/good-practices/) for historical background. The original image `resources/59fps.jpeg` must remain part of the project assets. `different-maps`, `history` and `score-handling` are **separate optional sibling extensions** to this base; the latter's Go API is not a JavaScript-only task.

### Learning Resources

- [MDN requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)
- [MDN animation performance and frame rate](https://developer.mozilla.org/en-US/docs/Web/Performance/Animation_performance_and_frame_rate)
- [MDN keyboard events](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent)
- [MDN CSS transform](https://developer.mozilla.org/en-US/docs/Web/CSS/transform)
- [Chrome performance tooling](https://developer.chrome.com/docs/devtools/performance/)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Full Stack JS projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
