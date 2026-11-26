## 🌟 Virus19 🦠

In the previous lessons you have seen some examples of values reassignement
along the way. Here are two more examples:

```js
let mainHouse = { door: 'blue' }
let acidHouse = { door: 'blue' }

mainHouse = 'destroyed'
acidHouse.door = 'red'
```

First, the object `mainHouse` has been replaced by the string `destroyed`.

Second, the door of `acidHouse` has been repainted with the color `red`.

You will now have to find a way to prevent this... A way of "freezing" your
objects if you will...

[Object.freeze](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/freeze)

### Instructions

Level 4 Alert! A very smart `virus19` has escaped the laboratory! You have 5
mins to fight this virus on two fronts:

- First freeze the object `virus19` so that it cannot mutate!
- Then release the countermeasure by declaring `vaccine` which will be a secure
  copy of the object `antivirus`.

> Our Business Is Life Itself \
> ― Umbrella Corporation's slogan


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`my-house`](../my-house/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** `Object.freeze` and secure (deep) copies.

### Implementation milestones

1. Freeze `virus19`.
2. Declare `vaccine` as a secure copy of `antivirus`.

### Independent test matrix

- [ ] Mutating `virus19` has no effect; changing `antivirus` does not change `vaccine`.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Object.freeze()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/freeze)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/virus19); original Git blob `f56c698f1b03e20b87b8db2e28a005fdaeabcb9e`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
