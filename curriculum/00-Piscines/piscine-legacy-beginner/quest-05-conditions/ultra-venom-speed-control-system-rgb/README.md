## 🌟 Ultra Venom Speed Control System (RGB)

### Instruction

You are writing the cooling controller of your new gaming PC. \
Declare a constant variable `fanSpeed` of the RPM _(revolutions per minute)_ of your
cooling fan.

Check the provided variable `temperature` to define the `fanSpeed` value:

- If the `temperature` is above `90` define it's value too `3200`
- If the `temperature` is above `70` define it's value too `1600`
- If the `temperature` is above `40` define it's value too `800`
- otherwhise set it's value to `0`


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`to-infinity-and-beyond`](../to-infinity-and-beyond/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Choosing a `const` value with ordered conditions.

### Implementation milestones

1. Compute the value with `else if` (or a ternary chain) and assign it once to `const fanSpeed`.

### Independent test matrix

- [ ] Temperatures 91, 90, 71, 41, 40.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Conditional (ternary) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/ultra-venom-speed-control-system-rgb); original Git blob `956cf8ec4c2db339732021ae761df608a8733bac`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
