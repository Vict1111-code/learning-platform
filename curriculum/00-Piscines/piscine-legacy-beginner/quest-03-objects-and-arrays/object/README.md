## Object

This exercise is about structuring multiple values together.

### Data Structures: Objects

In JS, `Object` are the most basic data structures, they are a way to group
values together.

They are like a bag of values.

#### Example

Remember that they are different types of variables:

```js
let currency = 'EURO'
let amount = 77.5
let cashPayment = false
```

Now we can group them all in an **object**, as objects are values too, let's
assign one to a `transaction` variable:

```js
let transaction = {
  currency: 'EURO',
  amount: 77.5,
  cashPayment: false,
}
console.log(transaction) // will show the object transaction
```

The variable `transaction` is declared and its value type is an object.

Let's explain each parts:

#### Object litteral syntax: `{}`

Starting with curly brackets `{}`, they are the delimiters of our object.

```js
let empty = {} // an empty object
```

#### Properties

They define what we want inside our objects. They are composed of two elements:

- a `key`
- and a `value`

```js
//                 ↙ begining of the declaration
let transaction = {
  //  ↙ property key
  currency: 'EURO',
  //           ↖ property value
}
// ↖ end of the declaration
```

We separate them with a `:`, to simplify, we will only use valid identifiers as
keys at the moment.

Each properties must be separated with a `,`

> Note that it's easier to always add a trailing `,` on every properties, but it
> is not required for the last property.

### Instructions

Declare a variable `human` which has a value **an object** with 3 properties:

- a `name` property of your name as a `String`
- an `age` property of your age as a `Number`
- a `secureLuggage` of a `Boolean` saying if your luggage contain dangerous
  things or not. _(still, for obvious security reasons)_

> “I paint objects as I think them, not as I see them.” \
> ― Pablo Picasso


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 2.

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Object literals.

### Implementation milestones

1. Declare `human` with `name`, `age`, `secureLuggage`.

### Independent test matrix

- [ ] Property types are correct.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Working with objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/object); original Git blob `2aca794c436fd8cebca972ba06d7facba950ab3c`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
