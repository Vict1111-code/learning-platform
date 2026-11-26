## Colorful arms

> JSPowered Mode

### Context

Your robot is already impressive, but you can make it even more eye-catching! Or at least, make it show off its colorful arms to the world!

> Follow the instructions, ask your peers if you are stuck and stay motivated because you are close to the goal!
> Follow every hint you have in the subject!
> Continue on the code from last exercise, and change the file names!

### Instructions

After finishing these tasks, you will be able make your robot's arms change to beautiful colors!

#### Task 1:

Let's put a third button in the top right corner of the page with an id `arm-color`, that will change the arms color. Add it in the HTML structure:

```html
<button id="arm-color">Change robot's arm colors</button>
```

Add the button style in the CSS file:

```css
#arm-color {
  position: fixed;
  top: 170px;
  right: 30px;
  padding: 10px;
  z-index: 2;
}
```

Also replace the ``button` element styles with this block:

```css
button {
  border-radius: 50px;
  padding: 10px;
  z-index: 1;
  position: fixed;
  top: 30px;
  right: 30px;
}
```

Do you see how prettier the buttons turned to be?

#### Task 2:

In the JS file, like in the previous exercise, get the following elements:

- The button with the ID `arm-color`.
- The left and right arm elements with the IDs `arm-left` and `arm-right`.

#### Task 3:

In the code example below, we show you the variable `randomColor` which stores a random color each time we use it.

- Create a function that applies the random color to both arms by changing their `backgroundColor`every time the function is called.
- Then add an `event listener` on `click event` for the button with ID `arm-color`.

### Code Example:

```js
// Select the button with id 'arm-color'
//...Here

// Select the left and right arm elements
//...Here

// Your function that gets triggered when clicking the new button

const handleChangeArmColor = (event) => {
  // Generate a random color
  const randomColor = `#${Math.floor(Math.random() * 16777215).toString(16)}`;

  // Apply the random color to both arms
  //...Here
};

// Attach the handleChangeArmColor function to the 'arm-color' button
armColorButton.addEventListener("click", handleChangeArmColor);
```

### Expected result

You can see an example of the expected result [here](https://youtu.be/viQymmWw6wo)

**`Prompt Example:`**

- "How do I change the background color of multiple elements in JavaScript?"


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`first-hello`](../first-hello/README.md).

## Skills, Tech Stack & Concepts

HTML, CSS and JavaScript in the browser. **Focus:** Functions that change several elements. Selecting several elements, writing a function that applies a random colour to both, and wiring it to a click.

### Implementation milestones

1. Add the `arm-color` button and the new button styles.
2. Select the button and both arms.
3. Write a function that sets the same `randomColor` on both arms and call it on click.

### Independent test matrix

- [ ] Both arms change together on every click.
- [ ] Earlier buttons still work.

### Original audit and source boundaries

The official subject has no public peer-audit file; AI.GO exercises are checked by the platform's code editor. Use the exact variable, function, `id`, class and file names from the statement. Use AI tools to understand concepts, not to produce the answer.

## Learning Resources

- [MDN — HTMLElement.style](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/AI.GO/colorful-arms); original Git blob `8ecdea509532d6a4bcd6ccb3eeaf39937d5e27cc`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [AI.GO Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
