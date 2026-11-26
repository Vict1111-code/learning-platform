## Neuron

### Instructions

Create a function named `neuron`, that enables your AI/bot to learn to mutate data into a more usable shape. You can see how it works from the example.

### Example

```js
neuron([
  'Questions: what is ounces? - Response: Ounce, unit of weight in the avoirdupois system',
  'Questions: what is ounces? - Response: equal to 1/16 pound (437 1/2 grains)',
  'Questions: what is Mud dauber - Response: Mud dauber is a name commonly applied to a number of wasps',
  'Orders: shutdown! - Response: Yes Sr!',
  'Orders: Quote something! - Response: Pursue what catches your heart, not what catches your eyes.'
])

// output
{
  questions: {
    what_is_ounces: { question: 'what is ounces?', responses: [
        'Ounce, unit of weight in the avoirdupois system',
        'equal to 1/16 pound (437 1/2 grains)'
    ] },
    what_is_mud_dauber: { question: 'what is Mud dauber', responses: [
        'Mud dauber is a name commonly applied to a number of wasps'
    ] }
  },
  orders: {
    shutdown: { order: 'shutdown!', responses: ['Yes Sr!'] },
    quote_something: { order: 'Quote something!', responses: [
        'Pursue what catches your heart, not what catches your eyes.'
    ] }
  }
}
```

---

## Skills, Tech Stack & Concepts

- **Original exercise focus:** Create a function named neuron , that enables your AI/bot to learn to mutate data into a more usable shape. You can see how it works from the example. 
- **Core concepts:** JavaScript data processing, algorithms, and control-flow reasoning.
- **Tech stack:** JavaScript, ECMAScript standard built-ins and task-specified runtime.
- **Prerequisites:** Variables, functions, strings, array/object operations and earlier basic quests.
- **Expected outcomes:** Produce exactly the specified results, identify unusual input types, test edge cases and explain any algorithmic complexity.
- **Estimated difficulty:** Intermediate (provisional).

## Learning Resources

- [MDN Objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects)
- [MDN Arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [JavaScript.info](https://javascript.info/)

---

**Navigation:** [↑ Quest 8](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
