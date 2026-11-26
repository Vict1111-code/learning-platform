## Match Cron

### Instructions

Create a function named `matchCron`, which accepts a valid cron `string`, and a valid `Date`. Your function should return `true` if the pattern matches the `Date`.

> You only need to implement numbers and `*`.
> Other complex patterns are **not** required.

Only valid patterns will be tested.

### Example

```js
matchCron('9 * * * *', new Date('2020-05-30 18:09:00')) // -> true
matchCron('9 * * * *', new Date('2020-05-30 19:09:00')) // -> true
matchCron('9 * * * *', new Date('2020-05-30 19:21:00')) // -> false
//         | | | | |
//         | | | | +- Day of the Week   (range: 1-7, 1 is Monday)
//         | | | +--- Month of the Year (range: 1-12)
//         | | +----- Day of the Month  (range: 1-31)
//         | +------- Hour              (range: 0-23)
//         +--------- Minute            (range: 0-59)
```

### Notions

- [crontab.guru](https://crontab.guru/)
- [Date](https://devdocs.io/javascript/global_objects/date)

---

## Skills, Tech Stack & Concepts

- **Original exercise focus:** Create a function named matchCron , which accepts a valid cron string , and a valid Date . Your function should return true if the pattern matches the Date . > You only need to implement numbers and . > Other complex patterns are not requir
- **Core concepts:** text matching, string operations and regular expressions.
- **Tech stack:** JavaScript, ECMAScript standard built-ins and task-specified runtime.
- **Prerequisites:** Variables, functions, strings, array/object operations and earlier basic quests.
- **Expected outcomes:** Produce exactly the specified results, identify unusual input types, test edge cases and explain any algorithmic complexity.
- **Estimated difficulty:** Intermediate (provisional).

## Learning Resources

- [MDN Objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects)
- [MDN Arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [JavaScript.info](https://javascript.info/)

---

**Navigation:** [↑ Quest 7](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
