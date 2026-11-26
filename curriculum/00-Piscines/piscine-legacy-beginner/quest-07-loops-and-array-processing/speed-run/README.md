## Speed run

### Instructions

You are making the score board of a speed run event.

Speed running means doing something (usually a game) in the least amount of time
possible.

Declare a function `scoreboard` that takes an array of `scores`

Each `score` is an object with 2 properties:

- `name` the name of the participant
- `duration` the duration of the performance of the participant (in seconds)

Operations that must be done by your function:

- Use `.filter` to only select `scores` with a `duration` lower than 12 minutes
- Use `.map` format each results in a string

> format example: `{ name: 'Noura', duration: 235 }` -> `Noura, 235 seconds`

**Complete Example**:

```js
let result = scoreboard([
  { name: 'Noura', duration: 235 },
  { name: 'Maitha', duration: 927 },
  { name: 'Muntaser', duration: 122 },
])

console.log(result) // ['Noura, 235 seconds', 'Muntaser, 122 seconds']
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`olympic`](../olympic/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Sorting objects and formatting a scoreboard.

### Implementation milestones

1. Sort scores by duration and format lines as specified.

### Independent test matrix

- [ ] Ties.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Array.prototype.sort()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/speed-run); original Git blob `048cff17acb387947d32bd8d7b98143b623f43d1`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
