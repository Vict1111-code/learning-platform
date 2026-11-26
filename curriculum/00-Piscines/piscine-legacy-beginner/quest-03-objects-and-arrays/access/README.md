## Access 🔑

Now that we know how to define objects, let's start to use them

### The dot opperator `.` (property accessor)

Let's start with getting values from them. Well, turns out you already have been
doing it a lot, remember `console.log` ?

The `.` here is _accessing_ the property `log` from the `console` object.

Taking the previous example `transaction` object, we can access properties from
it using `.` same way we got the `log` function:

```js
let transaction = {
  currency: 'EURO',
  amount: 77.5,
  cashPayment: false,
}

console.log(transaction) // Will log the whole transaction
console.log(transaction.amount) // will only log the amount of the transaction
```

Accessing a property with `.` only give you it's value, and because it is a
value you can use it like any other values:

```js
let taxes = 1.2 // let's define 20% taxes
let transaction = {
  currency: 'EURO',
  amount: 77.5,
  cashPayment: false,
}

const totalWithTaxes = transaction.amount * taxes

console.log(totalWithTaxes) // will log 93 (77.5 * 1.2)
```

### Instructions

We will provide a `human` variable of type object just like the one you did in
the previous exercise

Your job will be to decompose each property in its own variable:

- define a `name` variable with the value of the `name` property of the `human`
  variable
- same for `age`
- and same for `secureLuggage`


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`object`](../object/README.md) — the statement says "just like the one you did in the previous exercise".

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Dot notation access.

### Implementation milestones

1. Copy each property of `human` into its own variable.

### Independent test matrix

- [ ] Values equal the provided object's properties.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Property accessors](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Property_accessors)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/access); original Git blob `5cc51c3d64fd1c844bd2e6008199453252cc941c`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
