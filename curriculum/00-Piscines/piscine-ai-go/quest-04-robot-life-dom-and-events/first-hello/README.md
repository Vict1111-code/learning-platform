## First hello

> JSPowered Mode

### Context

Your robot winked, but you can make it talk too! Or at least, make it say his first hello to the world!

> Follow the instructions, ask your peers if you are stuck and stay motivated because you are close to your goal!
> Follow every hint you have in the subject!
> Continue on the code from last exercise, and change the file names!

### Instructions

Now that you know how to make your creation move, what about making it communicate its first words to the world?

After finishing these tasks, you will be able to display and hide `Hello World` in the `torso` of your robot by clicking on a second button.

#### Task 1:

Let's put a second button in the top right corner of the page, that will add some text when clicked. Add it in the HTML structure:

```html
<button id="speak-button">Click me to speak</button>
```

Add the button style in the CSS file:

```css
button#speak-button {
  top: 100px;
}
```

Also add this class to style the text we will add:

```css
.words {
  text-align: center;
  font-family: sans-serif;
}
```

#### Task 2:

In the JS file, like in the previous exercise, get the HTML `button` element with id `speak-button` and add an `event listener` on `click event`, triggering a `function` that will:

- Select the torso element with id="torso".
- Check if a div with the class words already exists inside the torso element.
- If it exists, remove the existing div.
- Otherwise:
  - Create a new HTML element of type div.
  - Set its text content to "Hello World".
  - Set its class name to words, as defined in the CSS.
  - Use the append method to add the new div inside the torso element.

### Code Example:

```js
// Select the button with id 'speak-button'

//...Here

//Your function that gets triggered when clicking the new button
const handleSpeakClick = (event) => {
  // Select the torso element where the text will be added or removed
  const body = document.querySelector("#torso");

  // Check if a div with the class 'words' already exists inside the torso
  const existingDiv = document.querySelector("#torso .words");

  if (existingDiv) {
    // If the "Hello World" text exists, remove it from the torso
  } else {
    // If the "Hello World" text does not exist, create and append it
    // Create a new div element
    // Add the 'words' class to the div
    // Set the text content to "Hello World!"
    // Append the new div to the torso element
  }
};

// Attach the handleSpeakClick function to the 'speak-button' button
//...Here
```

### Expected result

You can see an example of the expected result [here](https://youtu.be/PuyEdAA0wy4)

**`Prompt Example:`**

- "How can I add and remove text in an element with a button click in JavaScript?"


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`first-wink`](../first-wink/README.md).

## Skills, Tech Stack & Concepts

HTML, CSS and JavaScript in the browser. **Focus:** Create and remove elements. `document.createElement`, `className`, `textContent`, `append`, `querySelector` and `remove`.

### Implementation milestones

1. Add the `speak-button` and the `words` class.
2. On click, remove the `.words` div from `#torso` if it exists.
3. Otherwise create a `div.words` with `Hello World` and append it.

### Independent test matrix

- [ ] Repeated clicks alternate between showing and hiding one message.
- [ ] There is never more than one `.words` div.

### Original audit and source boundaries

The official subject has no public peer-audit file; AI.GO exercises are checked by the platform's code editor. Use the exact variable, function, `id`, class and file names from the statement. Use AI tools to understand concepts, not to produce the answer.

## Learning Resources

- [MDN — createElement()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement)
- [MDN — Element.remove()](https://developer.mozilla.org/en-US/docs/Web/API/Element/remove)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/AI.GO/first-hello); original Git blob `35c9d896f1940415d937ce4dd15993849fff64ec`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [AI.GO Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
