## About Time

### Instructions

Create the function `ultimateScoreboard` that takes an array of scores, and a
`count` and produce the **ULTIMATE** score board:

- Only show the TOP `count` peoples
- Format durations in `minutes:seconds`

  > ex: `123` -> `02:03` (123 seconds = 2 minutes and 3 seconds)

- Format each scores with first the position in the scoreboard from `1`, then
  the formated `duration` described previously and finally the name

  > ex: `[{ name: 'Wasan', duration: 93 }]` -> `['#01 - 01:33, Wasan']` \
  > note that numbers lower than 10 must be padded with a leading 0

**Example**:

```js
let scores = [
  { name: 'Wasan', duration: 93 },
  { name: 'Muntaser', duration: 122 },
  { name: 'Noura', duration: 235 },
  { name: 'Maitha', duration: 927 },
]

let scoreboard = ultimateScoreboard(scores, 3)

console.log(scoreboard) /* [
  '#01 - 01:33, Wasan',
  '#02 - 02:02, Muntaser',
  '#03 - 03:55, Noura',
]
```

> This time, no more instructions, find the steps yourselfs, good luck !


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`speed-run`](../speed-run/README.md) — this is its "ultimate" version.

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Top-N, `mm:ss` formatting and padding.

### Implementation milestones

1. Sort, keep `count`, format durations and positions.

### Independent test matrix

- [ ] `123` → `02:03`.
- [ ] `count` larger than the list.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — String.prototype.padStart()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/padStart)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/about-time); original Git blob `4aa98929d7c7fdcefda5d408098f5725e424c024`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
