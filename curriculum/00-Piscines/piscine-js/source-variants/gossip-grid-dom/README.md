## Gossip grid

### Instructions

Good information is the pillar of society, that's why you've decided to dedicate your time to reveal the powerful truth to the world and deliver essential and strong news: you're launching a gossip grid.

Create the function `grid` which displays all the `gossips`, provided in the data file below, as cards on a grid (in the same order).
They must be `div` with the `gossip` class.

The first `gossip` card must be a `form` with a `textarea` and a submit button with the text `Share gossip!` that allows to add a new gossip to the list.

Create 3 `type="range"` inputs with the class `range`, all wrapped in a `div` with the class `ranges`:

- one with `id="width"` that control the width of cards _(from 200 to 800 pixels)_
- one with `id="fontSize"` that control the font size _(from 20 to 40 pixels)_
- one with `id="background"` that control the background lightness _(from 20% to 75%)_

> _tips:_ use `hsl` for colors

### Notions

- [`<form>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/Form)
- [`<input>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/Input): [`text`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input/text), [`range`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input/range)

### Files

You only need to create & submit the JS file `gossip-grid.js` ; we're providing you the following files to download (click right and save link) & test locally:

- the HTML file [gossip-grid.html](./gossip-grid.html) to open in the browser, which includes:

  - the JS script which will allow to run your code
  - some CSS pre-styled classes: feel free to use those as they are, or modify them

- the data file [gossip-grid.data.js](./gossip-grid.data.js) from which you can import `gossips`

### Expected result

You can see an example of the expected result [here](https://youtu.be/nbR2eHBqTxU)


---

## Reconstruction learning guide (editorial; original statement above unchanged)

### Source variant status

This is an **alternate, separately published official 01edu source version**, not a confirmed additional Galaxy unlock node or mandatory new exercise. Compare with the existing unsuffixed Quest 06 subject before deciding which source version to implement. All files distributed inside the pinned official subject directory are restored here.

### Prerequisites

JavaScript, DOM selectors, browser events, HTML and CSS; complete earlier Quest 06 source exercises or equivalent practice.

## Skills, Tech Stack & Concepts

Browser DOM manipulation, HTML fixtures, JavaScript event handlers, selectors, CSS classes and source-version comparison.

### Implementation milestones

1. Read the exact original variant statement and its bundled HTML/JS fixtures.
2. Compare instructions and required functions to the unsuffixed source exercise.
3. Implement and test the specified version without blending contradicting requirements across variants.
4. Explain observed behavior and test edge cases independently.

## Learning Resources

- [MDN — DOM introduction](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction)
- [MDN — DOM events](https://developer.mozilla.org/en-US/docs/Web/API/Event)
- [JavaScript.info — Document](https://javascript.info/document)

### Official provenance

[Original subject version](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/gossip-grid-dom); source README Git blob `f7acd449683580b937f935882e3f5bb5f47dc808`. No source peer-audit directory was present at the pinned subject root; this guide is not an audit.
