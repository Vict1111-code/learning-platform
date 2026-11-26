## Greedy Url

### Instructions

Create 3 functions, which accept a `string` which we'll refer to as the `dataSet`. Your function should return an array of strings.

- `getURL`: returns all URLs present in the `dataSet`.
- `greedyQuery`: returns URLs from the `dataSet`, with at least 3 query parameters.
- `notSoGreedy`: returns URLs from the `dataSet`, with at least 2, but not more then 3 query parameters.

Example `dataSet`:
```
qqq http:// qqqq q qqqqq https://something.com/hello qqqqqqq qhttp://example.com/hello?you=something&something=you
```

> Only http and https URLs are valid.
  You can search for greedy quantifiers for help.

### Notions

- [Learn RegEx](https://github.com/ziishaned/learn-regex)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`about-time`](../about-time/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Regular expressions with quantifiers.

### Implementation milestones

1. `getURL`, `greedyQuery`, `notSoGreedy` using regex.

### Independent test matrix

- [ ] Only http/https; query-parameter counts at the limits.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Regular expressions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/greedy-url); original Git blob `17188a5773201e5cfec4a213781e93e43ab3ab1f`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 7](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
