## To Infinity And Beyond

### The `else if` keyword

Last keyword of the serie, this one combine the two previous keywords to allow
to chain conditions:

```js
if (temperature < 8) {
  console.log('very cold !')
} else if (temperature < 16) {
  console.log('still too cold...')
} else if (temperature < 24) {
  console.log('getting warmer')
} else if (temperature < 32) {
  console.log('nice :)')
} else {
  console.log('Too hot !!!')
}
```

You can chain as mainy as you want, the syntax is similar to the if.

### Instructions

The year is 2042 Elon's dream came true He now has spaceship lines to mars and
to the moon and a big pool of candidates who all want to go to space but there
is still a heavy selection process based on:

- number `candidate.physicalAptitudes` from `0` to `100`
- boolean `candidate.noFamily`

You have to create a condition to go to Mars which is always the most demanded
destination for this destination:

- if the candidate `physicalAptitudes` are below `80`, he must stay on `'earth'`
- only candidates with `noFamily` can go on `'mars'`
- otherwhise they can still go to the `'moon'`

You must log which planet the `candidate` can access

> And there seems to be no sign of intelligent life anywhere. \
> ― Buzz Lightyear


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`seeker-of-truth`](../seeker-of-truth/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** `else if` chains.

### Implementation milestones

1. Implement the destination rules in order.

### Independent test matrix

- [ ] Boundary at 80 aptitude.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — if...else](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/if...else)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/to-infinity-and-beyond); original Git blob `65e12635ee424e018c079debbdd34ca1d607f479`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
