## Security

### AND + OR (`&&` + `||`)

Combining `&&` and `||` builds complex logical conditions.

You can use `()` to group them.

### Instructions

The infamous **virus19** is spreading ! As an airport control agent your role is
to ensure that the traveler is safe for his flight.

You must define the `traveler.isImmune` property to `true` if either:

- both `traveler.alreadyHadTheVirus` and `traveler.recovered` are `true`
- or `traveler.isVaccinated` is `true`


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`time-to-pay`](../time-to-pay/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Grouping `&&` and `||` with parentheses.

### Implementation milestones

1. Set `traveler.isImmune` according to both rules.

### Independent test matrix

- [ ] Each combination of the three flags.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Operator precedence](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/security); original Git blob `f3b88edf683387a116ba30984fe71dc69d233246`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
