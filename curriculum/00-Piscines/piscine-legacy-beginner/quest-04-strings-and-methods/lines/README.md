## Lines

### The new line character `'\n'`

One other special characters in strings is the `\n` (new line), we use it to
represent a new line without having to have a new line in our string.

Also the single and double quote delimited strings can't actually have literal
new lines:

```js
let fewlines = "\nHello👏\nThere👏\n";
// Same string but with literal new lines:
let usingLiteral = `
Hello👏
There👏
`;
```

You can use the literal `\n` character to split text on each lines:

```js
let splitted = `
Hello👏
There👏
`.split("\n");

console.log(splitted); // ['','Hello👏','There👏', '']
// Note that empty lines becomes empty strings !
```

### Instructions

You have been recruited to analyse a bunch of poems, your first task is to count
the number of lines.

- Declare a variable `linesCount` of the number of lines from the provided
  `poem` variable.

However, you must ignore empty lines in the beginning and the end using the `trim`
string method.

### Notions

- [devdocs.io/javascript/global_objects/string/trim](https://devdocs.io/javascript/global_objects/string/trim)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`mirror`](../mirror/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** `trim` and counting lines with `split('\n')`.

### Implementation milestones

1. Trim `poem`, then count lines.

### Independent test matrix

- [ ] Leading/trailing blank lines are not counted.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — String.prototype.trim()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/trim)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/lines); original Git blob `8ad682e1c4bafbe7d182bee4b37aef3a39bf783b`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
