## 🌟 My House 🏠

One should be aware that copying an objet in Js is not a straightfoward process.
Let's try with an object `mainHouse`. Given what we know, the first instinct
would be to do something like this:

```js
let mainHouse = {
  door: 'blue',
  rooms: {
    bedrooms: 2,
    bathrooms: 1,
  },
}

let sameHouse = mainHouse
```

If we `console.log` both `mainHouse` and `sameHouse` we will obtain exactly the
same output:

```js
console.log(mainHouse) // { door: 'blue', rooms: 3 }
console.log(sameHouse) // { door: 'blue', rooms: 3 }
```

So far, so good. Now, let's get into the issue. Let's paint the door of
`mainHouse` in `red`.

```js
mainHouse.door = 'red'
```

If we `console.log` both `mainHouse` and `sameHouse` we will now obtain:

```js
console.log(mainHouse) // { door: 'red', rooms: 3}
console.log(sameHouse) // { door: 'red', rooms: 3}
```

But wait a second... we just wanted to paint the door of `mainHouse`. What
happened here? Why are both doors painted in red?

Well, unlike primitives that can not changes, _(the number `1` will always be
the number `1`)_ objects can mutate.

You can add, delete and update properties, so if two different variables are
assigned to the same object value, they will both mutate the same object.

We call that a reference, not a copy.

There are multiple ways to copies objects. Understanding the limitations of each
of these ways is very important. Which is why this time, you will have to do a
bit of research...

### Instructions

We will declare the same `mainHouse` seen in the lesson above.

- Declare `acidHouse` which will be a `shallow copy` of `mainHouse`.
- Declare `deepHouse` which will be a `deep copy` of `mainHouse`.

> Not in my house! \
> ― Dikembe Mutombo


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`half-a-million`](../half-a-million/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Shallow versus deep copies.

### Implementation milestones

1. `acidHouse` as a shallow copy (spread).
2. `deepHouse` as a deep copy (e.g. `structuredClone`).

### Independent test matrix

- [ ] Changing a nested value in `mainHouse` affects only the shallow copy.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — structuredClone()](https://developer.mozilla.org/en-US/docs/Web/API/structuredClone)
- [MDN — Spread syntax](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/my-house); original Git blob `590e51526228377e04292daa67800b92a19b63e0`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
