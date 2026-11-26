## Keymaker

![keymaker](https://user-images.githubusercontent.com/231748/112028342-f8461b80-8b2f-11eb-81da-f959cd146770.jpg)

### String as keys

So far we only used `identifiers` as keys for our `Objects`, but they are more
flexible than variables as you can use **any** strings you want !

#### Declaring objects with `strings` as `keys`

When we want to use `Strings` that is not a valid `identifier` we must add
string delimiters:

```js
let usingIdentifier = { valid: true }
let usingString = { valid: true } // they are the same
```

But this syntax allow us more flexibility, if we need it:

```js
let usingSpace = {
  'Still valid !': true,
  "double quotes works too": 1337,

  // but be careful:
  `backtick quote DO NOT WORK !`: false,
  // because of placeholders, they can not be used as easly :(
  // we will see a way to make that work later on :)
}
```

Has we can see, here in usingSpace, I have 2 spaces and a special character, but
that still works, handy !

#### Accessing properties with `strings` as `keys`

And the most usefull one is actually to access properties values using strings
as keys, for that, much like when we wanted to use a number to access a property
in our arrays, we use `[value]` _(square brackets)_:

```js
let usingSpace = { 'Still valid !': true }

console.log(usingSpace['Still valid !']) // true !
```

#### Assigning a properties value with `strings` as `keys`

Much like arrays too, no surprise here:

```js
usingSpace['New key form string'] = 55
```

It's the same old recipe, we access + use the `=` _(assign operator)_ to set the
value.

### Instructions

Now that your are a true **Keymaker** you have a few tasks to do to assert your
power.

- declare an object `whiteRabbit` with a key that is the rabbit emoji 🐰 with
  the value of your choosing
- declare a variable `traitor` that contains the value from the property
  `'Mr. Reagan'` of the provided `secretData` object

> Another way. Always another way. \
> ― The Keymaker


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`alter-ego`](../alter-ego/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** String keys and bracket notation.

### Implementation milestones

1. Use 🐰 as a key in `whiteRabbit`.
2. Read `'Mr. Reagan'` from `secretData`.

### Independent test matrix

- [ ] Bracket notation for keys with spaces or emoji.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Property accessors](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Property_accessors)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/keymaker); original Git blob `11a2f200eb7dba31e50ef959977c9793c05bdfcf`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
