## First Function

> Mindful AI mode

### Context

Your robot will need to start executing custom tasks, and to do that, you'll need to program its `functions`. Functions are like commands that tell robot exactly what to do.

You can create your own functions to give your robot unique abilities and make it more efficient!

### AI-Powered Learning Techniques

**Reflective Practice Technique:**
This type of prompt encourages you to reflect on the concepts you’ve just learned, reinforcing your understanding by applying the concepts in different contexts or scenarios.

Find the examples across the subject ;)

### Concepts

Remember this example of function call ?

```js
//       ↙ identifier, like variables
console.log("Hello There !"); // <- function call happening here
//          ↖ open paren + argument + close paren
```

There, we saw how to call and use "built-in" functions.

Here, now, we are going to learn how to declare our owns. This will gives us even more freedom to build our own logic.

### Declaring a function

Here, we’ll learn how to declare a function in a `variable`. This gives your robot more freedom to perform custom tasks.

We'll use the `ArrowFunctionExpression` syntax to declare a function:

```js
//    ↙ normal variable     ↙ beginning of the scope of the function
let myFirstFunction = () => {
  //                    ↖ parens () for arguments and the arrow => for syntax
}; // <-end of the scope of the function
```

### Calling a Function

Once declared, you can call the function using the parentheses `()`:

```js
myFirstFunction(); // This will call the function, but nothing happens yet
```

### Adding Instructions

Very much like an if statement a function has a scope. The scope in between the curly braces `{}` is where the action happens. Let's add something to the scope of our function:

```js
let myFirstFunction = () => {
  console.log("Robot is now active!");
};
```

Now, when you call `myFirstFunction()`, Robot will log a message in the console:

```js
myFirstFunction(); // Output: "Robot is now active!"
```

> We actually declared, then called the function and gave it this single instruction, `console.log('Robot is now active!')`.

#### **`Prompt Example`**:

- "How do you call a function in JavaScript, and what happens if the function contains no instructions?"

#### **`Video Resource`**:

- [Functions in depth.](https://www.youtube.com/watch?v=0lp0d-Uxy4o)

### Instructions

#### Task 1:

You are a robot made by a scientist called Rick and you want to know your purpose.

- Declare a function named `ask` that `log` 'What is my purpose ?' in the console
- Declare a function named `reply` that `log` 'You pass butter.' in the console
  Then call the `ask` and the `reply` each once, in that order.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`good-recipe`](../good-recipe/README.md).

## Skills, Tech Stack & Concepts

HTML, CSS and JavaScript in the browser. **Focus:** Declare your own functions. Arrow function expressions stored in variables, function scope, and calling functions with `()`.

### Implementation milestones

1. Declare `ask` that logs `What is my purpose ?`.
2. Declare `reply` that logs `You pass butter.`.
3. Call `ask` then `reply` once each.

### Independent test matrix

- [ ] Logged text matches exactly, including the space before `?`.
- [ ] Calls happen once each, in order.

### Original audit and source boundaries

The official subject has no public peer-audit file; AI.GO exercises are checked by the platform's code editor. Use the exact variable, function, `id`, class and file names from the statement. Use AI tools to understand concepts, not to produce the answer.

## Learning Resources

- [MDN — Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)
- [MDN — Arrow functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/AI.GO/first-function); original Git blob `a45187a6d6570410cd0a942773cb54767024b5ad`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [AI.GO Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
