## Unicode Technical Report 35

### Subject

Create a function named `format` which accepts a valid `Date` and a format `string`. Your function should return a correctly formatted string.

Your function must handle:
  - `y`
  - `yyyy`
  - `G`
  - `GGGG`
  - `M`
  - `MM`
  - `MMM`
  - `MMMM`
  - `d`
  - `dd`
  - `E`
  - `EEEE`
  - `h`
  - `hh`
  - `m`
  - `mm`
  - `s`
  - `ss`
  - `H`
  - `HH`
  - `a`

### Example
```js
const d = new Date('7 January 1985, 3:08:19')

format(d, 'HH(mm)ss [dd] <MMM>') // -> '03(08)19 [07] <Jan>'
```

### Notions

- [Unicode Date Field Symbol Table](https://www.unicode.org/reports/tr35/tr35-dates.html#Date_Field_Symbol_Table)

---

## Skills, Tech Stack & Concepts

- **Source task focus:**  Unicode Technical Report 35 Subject Create a function named format which accepts a valid Date and a format string . Your function should return a correctly formatted string. Your function must handle: - y - y
- **Concepts:** JavaScript functions, data transformations, algorithms and browser features as specified.
- **Tech stack:** ECMAScript and source-specified runtime.
- **Prerequisites:** Functions, collections, objects, strings and preceding exercises.
- **Learning objectives:** Meet the specification, test edge cases, justify type and algorithm behavior, and review relevant source assessment criteria.
- **Difficulty:** Intermediate (estimated).

## Learning Resources

- [MDN JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)
- [ECMAScript language reference](https://tc39.es/ecma262/)
- [JavaScript.info](https://javascript.info/)

---

**Navigation:** [↑ Quest 7](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
