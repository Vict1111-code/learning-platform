## Transform Objects

> Mindful AI mode

### Context

Imagine your favorite robot friend with all its cool features: a type, weight, and operational status.

In JavaScript, we use objects to group these properties together, making it easy to manage and tweak our robot’s settings. Let’s see how we can modify, add, or remove properties in a JavaScript object to make our robot even cooler!

### AI-Powered Learning Techniques

**Contextual Learning Technique:**
This strategy places learning within a real-world or practical context by having the AI relate concepts to scenarios you might encounter in everyday life or your work. It helps you understand the relevance of what you’re learning and how to apply it.

Find the examples across the subject ;)

### Concepts

### Modifying Objects

Let's start with a robot object:

```js
const robot = {
  points: 0,
  code: "75lai78wn",
};
```

### Adding a New Property

Give your robot a name:

```js
robot.name = "RoboMax";
```

### Changing a Property Value

Boost your robot’s points:

```js
robot.points = 10;
```

### Removing a Property

Remove a property:

```js
robot.code = undefined;
```

#### **`Prompt Example`**:

- "Think about your pet. How would you use an object to keep track of its name, age, and favorite food?"

- "You have a collection of books. How could you use an object to remember the title, author, and how many pages each book has?"

### Instructions

#### Task 1:

Modify the provided `robot` variable:

- Add a `model` property with the string value 'RX-78'.
- Add a `fullName` property that is the joined value of the `brand` and the `model` with a space in between. (`brand` and `model`are already defined in the provided `robot`)
- Add `10` to its `batteryLevel` property.

#### Task 2:

Let's move away from objects a bit, and discover a notion we will use later. `Duplicating a String with Placeholders`!

Declare a variable `duplicate` that repeats the provided variable `sentence`, separated by a comma and a space, and then adds an exclamation mark at the end.

> For example, if `sentence` is "Hello there", we expect "Hello there, Hello there!".

**What a good occasion to apply what you learned in using generative AI and documentations to understand duplicating a string with placeholders! Now you are capable to find the information everywhere;)**


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`objects-around`](../objects-around/README.md).

## Skills, Tech Stack & Concepts

HTML, CSS and JavaScript in the browser. **Focus:** Modify objects; first template literal. Adding, changing and removing properties, combining property values, and a first look at template-literal placeholders.

### Implementation milestones

1. Add `model: 'RX-78'` to `robot`.
2. Add `fullName` from `brand` and `model` with one space.
3. Add 10 to `batteryLevel`.
4. Declare `duplicate` as `sentence, sentence!` using placeholders.

### Independent test matrix

- [ ] `robot` is modified in place, not replaced.
- [ ] `duplicate` for `Hello there` is `Hello there, Hello there!`.

### Original audit and source boundaries

The official subject has no public peer-audit file; AI.GO exercises are checked by the platform's code editor. Use the exact variable, function, `id`, class and file names from the statement. Use AI tools to understand concepts, not to produce the answer.

## Learning Resources

- [MDN — Template literals](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals)
- [MDN — `delete` operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/delete)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/AI.GO/transform-objects); original Git blob `c9da92e9646c3e8400b2f4fc1b22a03320ae02a4`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [AI.GO Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
