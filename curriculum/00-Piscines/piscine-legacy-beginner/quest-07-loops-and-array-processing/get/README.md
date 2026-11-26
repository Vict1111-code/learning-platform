## Get

### Instructions

Create a function named `get` which takes two arguments:

- `src`: an object.
- `path`: a string representing a path.

Your function will return the value at the given `path` in the `src` object.

### Example:

```js
const src = { nested: { key: 'peekaboo' } }
const path = 'nested.key'
get(src, path) // -> 'peekaboo'
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`concat-str`](../concat-str/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Walking an object along a dotted path.

### Implementation milestones

1. Split `path` on `.` and descend into `src`.

### Independent test matrix

- [ ] Missing keys follow the statement example.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Property accessors](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Property_accessors)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/get); original Git blob `ef673e8de43d7380b0d96bdb85c02a16ba0a1a05`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
