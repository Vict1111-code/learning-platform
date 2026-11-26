## Alter Ego 🎭

You can change your objects in multiple ways:

- modify values of properties
- add new properties
- delete properties

### Modifying objects

Let's declare an object

```js
// we create our object with 2 properties
const user = {
  points: 0,
  code: '75lai78wn',
}
```

#### Adding a new property

```js
user.name = 'Martin' // we add a name to our user
```

The syntax is very similar to modifying a variable, the only difference is we
start **from** our user and use the `.` _(property accessor operator)_

#### Changing a property value

```js
user.points = 10 // set points to 10 points
```

The syntax is the same, if the property already exist, its value will be changed
!

#### Removing a property

```js
user.code = undefined // remove the value from a property
```

The trick here is to set its value to `undefined` as this will clear the value
of our property

### Instructions

Modify the provided `alterEgo` variable:

- add a `self` property with the string value `'altered'`.
- add a `fullName` property that is the joined value of the `firstName` and the
  `lastName` with a space in between.
- add `10` to it's `points` property


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`nested-objects`](../nested-objects/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Adding and updating properties.

### Implementation milestones

1. Add `self` and `fullName`; add 10 to `points`.

### Independent test matrix

- [ ] `alterEgo` is modified, not replaced.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Working with objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/alter-ego); original Git blob `06f10736888c46d461aacc293f44b05e65814171`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
