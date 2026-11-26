## Placeholders

Enough about numbers, let's check out what we can do with strings !

### Strings `` `${placeholders}` ``

The first one are `placeholders` for using values inside our strings, they have
there own syntax: `${}`.

#### Example

```js
console.log(`5 + 10 = ${5 + 10} = 15`) // -> 5 + 10 = 15 = 15
```

**Note that it only works using:** the `` ` `` backtick, not the `"` or `'`
quotes.

```js
// here, with the use of quotes instead of backticks, the placeholder is not evaluated and we see it as text:
console.log('5 + 10 = ${5 + 10} = 15') // -> 5 + 10 = ${5 + 10} = 15
```

### Instructions

We will provide a variable `name` and `age`. They will be pre-declared by us.

Declare a `presentation` variable of the string:

> `Hello, my name is` **name** `and I'm` **age** `years old`

But use placeholders to build the string you will put inside `presentation`.  
Put the values of the provided variables `age` and `name` inside those
placeholders.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`notorious`](../notorious/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Template literals.

### Implementation milestones

1. Build `presentation` with `${name}` and `${age}`.

### Independent test matrix

- [ ] Exact spacing and punctuation.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Template literals](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/placeholders); original Git blob `507fd59cea8eb6311aa1c4d113e46b163695ce4c`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
