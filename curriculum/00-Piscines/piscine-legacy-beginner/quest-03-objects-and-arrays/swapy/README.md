## Swapy

Like we did with `Objects`, we can modify our arrays.

### replacing an `Array` value

Let's look at an example of code:

```js
let weekDays = [
  'Monday',
  'Tuesday',
  'Wednesday',
  'Thursday',
  'Friday',
  'Saturday',
  'Sunday',
]

// Let's say I don't want Monday but a Second Sunday
weekDays[0] = 'Second Sunday'
```

In this example, we select the element at index `0` (with `weekDays[0]`) and
then assign it using the `=` (assign operator) the value `'Second Sunday'`

Now my array look like this:

```js
;[
  'Second Sunday',
  'Tuesday',
  'Wednesday',
  'Thursday',
  'Friday',
  'Saturday',
  'Sunday',
]
```

### Instructions

- You must replace the third element of the provided `replaceMe` array by the
  string `'great'`

Example:

```js
let replaceMe = ['pif', 'paf', 'pom']
//    expect -> ['pif','paf','great']
```

- You must swap the first and second element of the provided `swapMe` array.

Example:

```js
let swapMe = ['pif', 'paf', 'pom']
// expect -> ['paf','pif','pom'] (last element is untouched)
```

> You must modify the `swapMe` array, not create a new one !


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`pop-art`](../pop-art/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Replacing and swapping elements in place.

### Implementation milestones

1. Replace the third element of `replaceMe`.
2. Swap the first two elements of `swapMe` in place.

### Independent test matrix

- [ ] `swapMe` is the same array object afterwards.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/swapy); original Git blob `8d4082ab7906b909a38fa0fce5d2bd9ade51b0c5`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
