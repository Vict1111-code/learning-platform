## The Great Escape

### Escaping

**Quote delimiters** can be one of the tricky things to deal with.

Since they are used for delimiting text, they need a trick to include them in
our text.

For example, we want a `'` _(single quote)_ in or text, but use them as
delimiters:

```js
console.log('Houdini once said:')
console.log('Magic is the sole science not accepted by scientists,')
//                    Uh oh... ↙ JS thinks your string ends here
console.log(' because they can't understand it.')
//                       ...and new starts here ↖ that never finish !
// too bad ! a quote, ruined by quotes, ironic and very sad.
```

The `\` _(backslash)_ is used for that:

Everytime there is an _extra special_ character into your string, putting a `\`
in front of it will **escape** it and doing so will let JS understand you meant
the **litteral** following character and not the delimiter, _or whatever else
the character normaly means for a string_

### Instructions

Nothing can stop you now with that new knowledge. Like Houdini, master of
escapes, in this exercise you are going to **escape some strings**:

- Create a `escapeFromDelimiters` that includes all 3 quotes _(`` ` ``, `"` and
  `'`)_.

- Create a `escapeTheEscape` that includes a backslash _(`\`)_.

> “How did I escape? With difficulty. How did I plan this moment? With
> pleasure.” \
> ― Alexandre Dumas, The Count of Monte Cristo


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`placeholders`](../placeholders/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Escaping quotes and backslashes.

### Implementation milestones

1. Create `escapeFromDelimiters` with all three quote types.
2. Create `escapeTheEscape` with a backslash.

### Independent test matrix

- [ ] Strings parse without syntax errors.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — String escape sequences](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String#escape_sequences)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/the-great-escape); original Git blob `96bc4e4e234598d9c51aa06af79beeaf252d5b64`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
