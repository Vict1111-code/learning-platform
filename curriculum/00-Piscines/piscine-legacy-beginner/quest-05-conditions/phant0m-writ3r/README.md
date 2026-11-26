## PHANT0M-WRiT3R 👻

### Using functions in conditions

Any expressions is valid code inside conditions, that includes functions calls:

```js
// for example, we can uppercase to make sure it will match
// no mater if the name has upper or lower letter !
if ("Patrick Lemaire".toUpperCase() === "PATRICK LEMAIRE") {
  console.log("This is Patrick");
}
```

### Instructions

Your career as a rap ghost writer is at a dead end as inspiration seems to have
left for good, but you still have an ace up your sleeve, you will write a bot
`PHANT0M-WRiT3R` that find rhymes for you !

- Log the provided variable `word` if it ends with `ion` AND does not start
  with `'al'`.

### Notions

- [startsWith](https://devdocs.io/javascript/global_objects/string/startswith)
- [endsWith](https://devdocs.io/javascript/global_objects/string/endswith)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`what-9000`](../what-9000/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** `endsWith`, `startsWith` and combined conditions.

### Implementation milestones

1. Log `word` only if it ends with `ion` and does not start with `al`.

### Independent test matrix

- [ ] `motion`, `alion`, `hello`.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — String.prototype.endsWith()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/endsWith)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/phant0m-writ3r); original Git blob `8b806dbe505691975416124560a11e80df9af454`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
