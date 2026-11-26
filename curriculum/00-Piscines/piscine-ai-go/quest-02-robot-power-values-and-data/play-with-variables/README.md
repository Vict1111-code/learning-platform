## Play with variables

> Mindful AI mode

### Context

Remember that if things get a little hectic at times, take the time to get closer to your peers so that you can think, share and move forward together.

> Keep Going!

### AI-Powered Learning Techniques

**Clarification Technique:**

This type of prompt encourages the AI to explain a concept in detail, helping you gain a deeper understanding.

> Find the examples across the subject ;)

## Concepts

### Escape characters

**Quote delimiters** can be one of the tricky things to deal with.

Since they are used for delimiting text, they need a trick to include them in
our text.

For example, we want a `'` _(single quote)_ in our text, but use them as
delimiters:

```js
console.log('I keep trying , I can't give up! ')
// too bad a single quote, ruined the quote, get it ?
```

The `\` _(backslash)_ is used for that:

Every time there is an _extra special_ character into your string, putting a `\`
in front of it will **escape** it and doing so will let JS understand you meant
the **literal** following character and not the delimiter, _or whatever else
the character normally means for a string_

```js
console.log("I keep trying , I can't give up! ");

// Output: I keep trying, I can't give up!
```

#### **`Prompt Example`**:

"As a beginner, how do I include special characters in a string in JavaScript? Give me simple examples too."

### Assign re-assign

Remember the `let` keyword is used to declare new variables.

> Note that we can't have multiple variables with the same identifier otherwise JS wouldn't know which one is which.

If you redeclare a variable, it will crash!

But it is still possible to use the `=` (assignment operator) to change its value!

> Note that sometimes you may find variable declared with `const`. This means that the assignation is constant and can never be re-assigned!

> It is used to protect your code against errors, but you can always use `let` in its place..

> Also you may find online old code using var. We are trying to get rid of `var`s since 2015. It's ancient syntax and it was pretty problematic. Never use it! If you see code using it, try to find a more recent example. That one is outdated.

#### **`Prompt Example`**:

- "As a beginner, what is the difference between let and `const` in JavaScript?"
- "As a beginner, how do I reassign a value to an already declared variable in JavaScript?"

### Instructions

#### Task 1:

- Create a `escapeFromDelimiters` variable that includes all 3 quotes _(`` ` ``, `"` and
  `'`)_.

- Create a `escapeTheEscape` variable that includes a backslash _(`\`)_.

#### Task 2:

- The variable `power` has been declared and will be used during the tests.

- You must try to re-assign the power variable to the string value `levelMax`. But without re-declaring it!

---

> “How did I escape? With difficulty. How did I plan this moment? With
> pleasure.” \
> ― Alexandre Dumas, The Count of Monte Cristo


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`declare-everything`](../declare-everything/README.md).

## Skills, Tech Stack & Concepts

HTML, CSS and JavaScript in the browser. **Focus:** Escaping and re-assignment. Escape characters (`\`), the three quote delimiters, re-assigning with `=` versus re-declaring, and why `const` exists and `var` is avoided.

### Implementation milestones

1. Create `escapeFromDelimiters` containing a backtick, a double quote and a single quote.
2. Create `escapeTheEscape` containing a backslash.
3. Re-assign the provided `power` to `'levelMax'` without `let`.

### Independent test matrix

- [ ] The strings contain the literal characters, not syntax errors.
- [ ] `power` is not re-declared.

### Original audit and source boundaries

The official subject has no public peer-audit file; AI.GO exercises are checked by the platform's code editor. Use the exact variable, function, `id`, class and file names from the statement. Use AI tools to understand concepts, not to produce the answer.

## Learning Resources

- [MDN — Escape sequences](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String#escape_sequences)
- [MDN — `const`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/AI.GO/play-with-variables); original Git blob `b7dec513bed4d925cfa983f3d8f2faebb35747ee`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [AI.GO Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
