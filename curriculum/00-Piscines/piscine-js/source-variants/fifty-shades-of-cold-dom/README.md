## Fifty shades of cold

### Instructions

You've been asked to freshen a webpage atmosphere by displaying shades of cold colors.

Check the `colors` array provided in the data file below.

- Write the `generateClasses` function which creates a `<style>` tag in the `<head>` tag and generates, for each color of `colors`, a class setting the `background` attribute and taking the color as value, like following:

```css
.blue {
  background: blue;
}
```

- Write the `generateColdShades` function which creates a `<div>` for each color of the `colors` array whose name contains `aqua`, `blue`, `turquoise`, `green`, `cyan`, `navy` or `purple`.\
  Each `<div>` must have the corresponding generated class and display the name of the color, like following:

```html
<div class="blue">blue</div>
```

- The function `choseShade` is triggered when clicking on a `div`.\
  Write the body of this function, which receives the shade of the clicked element as argument, and replaces all the other elements class by the chosen shade.

### Notions

- [`head`](https://developer.mozilla.org/en-US/docs/Web/API/Document/head) / [style tag](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/style)
- [`className`](https://developer.mozilla.org/en-US/docs/Web/API/Element/className)
- [`classList`](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList): `contains()`, `replace()`

### Files

You only need to create & submit the JS file `fifty-shades-of-cold.js` ; we're providing you the following files to download (click right and save link) & test locally:

- the HTML file [fifty-shades-of-cold.html](./fifty-shades-of-cold.html) to open in the browser, which includes:

  - the JS script running some code, and which will also allow to run yours
  - some CSS pre-styled classes: feel free to use those as they are, or modify them

- the data file [fifty-shades-of-cold.data.js](./fifty-shades-of-cold.data.js) from which you can import `colors`

### Expected result

You can see an example of the expected result [here](https://youtu.be/a-3JDEvW-Qg)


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

[Original subject version](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/fifty-shades-of-cold-dom); source README Git blob `9ad8d2e840fd8c96869cbe906de039c63aa6c3ec`. No source peer-audit directory was present at the pinned subject root; this guide is not an audit.
