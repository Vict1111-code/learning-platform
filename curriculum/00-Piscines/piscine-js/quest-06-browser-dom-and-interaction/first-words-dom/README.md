## First words

### Resources

We provide you with some content to get started smoothly, check it out!

- Video [DOM JS - createElement & append](https://www.youtube.com/watch?v=J-A_pqTqGBU&list=PLHyAJ_GrRtf979iZZ1N3qYMfsPj9PCCrF&index=13)
- Video [Set an element's className](https://www.youtube.com/watch?v=h3b7H1ZKvFE&list=PLHyAJ_GrRtf979iZZ1N3qYMfsPj9PCCrF&index=16)
- Video [DOM JS - Set an element's properties](https://www.youtube.com/watch?v=4O6zSVR0ufw&list=PLHyAJ_GrRtf979iZZ1N3qYMfsPj9PCCrF&index=14)
- Video [DOM JS - Add an event listener to an element](https://www.youtube.com/watch?v=ydRv338Fl8Y)
- [Memo DOM JS](https://github.com/nan-academy/js-training/blob/gh-pages/examples/dom.js)

### Instructions

Now that you know how to make your creation move, what about making it communicate its first words to the world?

Let's put a second button in the top right corner of the page, that will add some text when clicked.
Add it in the HTML structure:

```
<button id="speak-button">Click me to speak</button>
```

Add the button style in the CSS file:

```
button#speak-button {
  top: 100px;
}
```

Also add this class to style the text we will add:

```
.words {
  text-align: center;
  font-family: sans-serif;
}
```

In the JS file, like in the previous exercise, get the HTML button element with `id` `speak-button` and add an event listener on `click` event, triggering a function that will:

- [create a new HTML element](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement) of type `div`
- set its [text content](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent) to "Hello there!"
- set its [`className`](https://developer.mozilla.org/en-US/docs/Web/API/Element/className) to `words`, that we just added earlier in the CSS
- use the [`append`](https://developer.mozilla.org/en-US/docs/Web/API/ParentNode/append) method to add it inside the `torso` element

### Code examples

Create a new element and add it inside the body:

```js
// create a new `div` element
const div = document.createElement('div') // the argument passed (string) is the html tag

// select the `body` and add the new `div` inside it
const body = document.querySelector('body')
body.append(div)
```

### Expected output

[This](https://youtu.be/Eq9liRCc-zA) is what you should see in the browser.

### Notions

- [`getElementById`](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementById)
- [`addEventListener`](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) / [`click` event](https://developer.mozilla.org/en-US/docs/Web/API/Element/click_event#javascript)
- [`createElement`](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement)
- [Text content of a HTML element](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent)
- [`className`](https://developer.mozilla.org/en-US/docs/Web/API/Element/className)
- [`append`](https://developer.mozilla.org/en-US/docs/Web/API/ParentNode/append)


---

## Reconstruction learning guide (editorial; original statement above unchanged)

### Prerequisites

Complete JavaScript Piscine DOM basics: `querySelector`, `createElement`, append operations, CSS selectors, and browser event listeners. The original statement refers to earlier DOM work; this prerequisite relationship is conceptual unless proven by official unlock metadata.

## Skills, Tech Stack & Concepts

JavaScript, Document Object Model, HTML/CSS, event listeners, callback functions, DOM state, input/output testing. **Focus:** Create text in the DOM via an event handler; this source references earlier button and DOM exercises.

### Implementation checkpoints

1. Read all instructions and preserve the exact official element IDs and class names.
2. Build the page and event handlers required by the source; do not substitute a framework.
3. Verify the original interaction after each user action, including repeated clicks.
4. Check browser console, DOM tree changes and event listener behavior independently.

### Authentic-source caveat

This pinned official `-dom` directory contains only `README.md` and no public peer audit or separate source fixtures. It is an independently named official statement, **not** proof of a distinct Galaxy node or unlock requirement.

## Learning Resources

- [MDN — Introduction to the DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction)
- [MDN — addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener)
- [JavaScript.info — Browser document](https://javascript.info/document)

### Source provenance

[Original 01edu statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/first-words-dom/README.md); original Git blob SHA `302341a6b953a53a14f189495fac16be3efd5913`. Original README text is preserved before this divider.

---

**Navigation:** [↑ Quest 6](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
