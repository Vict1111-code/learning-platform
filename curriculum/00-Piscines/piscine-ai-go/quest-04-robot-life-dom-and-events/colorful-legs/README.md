## Colorful legs

> JSPowered Mode

### Context

Your robot is cool! But you can make it even more striking! Or at least, make it show off its colorful legs to everyone!

> Follow the instructions, ask your peers if you are stuck and stay motivated because you are close to the goal!
> Follow every hint you have in the subject!
> Continue on the code from last exercise, and change the file names!

### Instructions

Just like you turned your robot's arms special in the last exercise, you will do the same now with the legs!

Follow the same

#### Task 1:

Let's put another button in the top right corner of the page with an id `leg-color`, that will change the legs color. Add it in the HTML structure:

```html
<button id="leg-color">robot's leg colors</button>
```

Add the button style in the CSS file:

```css
#leg-color {
  position: fixed;
  top: 240px;
  right: 30px;
  padding: 10px;
  margin-bottom: 20px;
  z-index: 2;
}
```

#### Task 2:

In the JS file, like in the previous exercise, get the following elements:

- The button with the ID `leg-color`.
- The left and right leg elements with the IDs `leg-left` and `leg-right`.
- Apply the random color to both legs by changing their `backgroundColor`.

### Expected result

You can see an example of the expected result [here](https://youtu.be/vnzQ0R-Ixl0)

**`Prompt Example:`**

- "What mistakes should I prevent while changing the background color of multiple elements in JavaScript?"


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`colorful-arms`](../colorful-arms/README.md).

## Skills, Tech Stack & Concepts

HTML, CSS and JavaScript in the browser. **Focus:** Applying the same pattern. Reusing a pattern you already built, and noticing duplicated code you could factor into one function.

### Implementation milestones

1. Add the `leg-color` button.
2. Select it and both legs.
3. Apply a random colour to both legs on click.

### Independent test matrix

- [ ] Legs change together; arms, eye and speech still work.
- [ ] Bonus: one helper function serves both arms and legs.

### Original audit and source boundaries

The official subject has no public peer-audit file; AI.GO exercises are checked by the platform's code editor. Use the exact variable, function, `id`, class and file names from the statement. Use AI tools to understand concepts, not to produce the answer.

## Learning Resources

- [MDN — Functions (reusable blocks of code)](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/Functions)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/AI.GO/colorful-legs); original Git blob `39ef5d8e6d25cb1ebf3ef1c325efa94db7b2570e`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [AI.GO Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
