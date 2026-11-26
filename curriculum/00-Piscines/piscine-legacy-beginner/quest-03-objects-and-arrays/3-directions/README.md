## 3 Directions

### Accessing an array value `[index]`

Since numbers are not valid identifiers we can not use the `.` operator to
access a value in an array, but we can use the `[index]` square brackets to
access a value.

Example:

```js
let numberList = [10, 20, 30, 40]
console.log(numberList[0]) // -> 10
console.log(numberList[3]) // -> 40
console.log(numberList[6]) // -> undefined
```

Since we start at `0`, `[0]` will get the value at the first index.

> note that if we try to access an element that doesn't exist we will get
> `undefined` as a value, just like non existing properties for an object.

#### Using the `.length` property

Another difference of the arrays is that they always keep track of how many
elements are inside them.

You can use the `.length` property to get this value:

```js
console.log([].length) // -> 0
console.log([1].length) // -> 1
console.log([1, 1, 1, 1].length) // -> 4
```

### Instructions

We provide you a variable `list` that contains some elements, you will have to
access them and assign their values to variables:

- a variable `first` of the first element of the `list`
- a variable `last` of the last element of the `list`
- a variable `kiss` of an array of 2 elements, the last and the first element of
  the `list`, in that order.

**Example:** if `list` is `[1,2,3]`

- `first` would be `1`
- `last` would be `3`
- `kiss` would be `[3, 1]`

>     🧑‍🎤 ............ Oh, ........... 🧑‍🎤
>     🎶 .. I wanna be last, yeah ... 🎶
>     🎵 . Baby let me be your last . 🎵
>     ✨ ... Your last first kiss ... ✨
>     ― One Direction


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`mixed-feelings`](../mixed-feelings/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Indexes, `.length` and the last element.

### Implementation milestones

1. `first`, `last`, `kiss = [last, first]`.

### Independent test matrix

- [ ] Works for any list length.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Array: length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/length)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/3-directions); original Git blob `4c130e7c9d9a2d1921d3a24c4f4b875060d12603`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
