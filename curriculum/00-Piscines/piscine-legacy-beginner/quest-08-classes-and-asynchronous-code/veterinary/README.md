## veterinary

### Instructions

There is a new veterinary in town!
To help him get introduced to your neighborhood, create an object `veterinary` with the following properties:

- an array of string `animalKnowledge` that will store all the animal species the new veterinary can treat,

- a function `canTreat` that will receive a string as an argument and will return a boolean indicating if the string is present in the veterinary `animalKnowledge` array,

- a function `respondClient` that will receive two string, the pet name and the animal species of the pet, and will return a string that will include `Yes` or `No` plus the pet name depending on whether the pet can be treated or not, as in the example below.

### Example

```js
veterinary.animalKnowledge.push('dog')
console.log(veterinary.canTreat('dog')) // true
console.log(veterinary.respondClient('Matias', 'dog')) // 'Yes, I can treat Matias'
console.log(veterinary.respondClient('Jack', 'parrot')) // No, I cannot treat Jack'
```

### Notions

- [this](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 7.

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Objects with methods and `this`.

### Implementation milestones

1. `animalKnowledge` array, `canTreat` and `respondClient` methods.

### Independent test matrix

- [ ] Unknown species.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — this](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/veterinary); original Git blob `bf77f1bb0717e74fa1ebbc0c0ca5ce16804f2975`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 8](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
