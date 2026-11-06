## Build brick and break

### Instructions

Today, your mission is to build a 3-column brick tower, maintain it and finally break it!

- Create a function `build` which will create and display the given amount of bricks passed as argument:

  - each brick has to be created as a `div` and added to the page at a regular interval of 100ms,
  - each brick will receive a unique `id` property, like following:

  ```html
  <div id="brick-1"></div>
  ```

  - each brick in the middle column has to be set with the custom data attribute `foundation` receiving the value `true`

- Each one of the two emojis in the top-right corner fires a function on click:

  - 🔨 triggers the function `repair`: write the body of that function, which receives any number of `ids`, and for each `id`, retrieves the HTML element and set a custom attribute `repaired` set to `in progress` if it is a brick situated in the middle column, and `true` if not
  - 🧨 triggers the function `destroy`: write the body of that function, which removes the current last brick in the tower

### Notions

- [`createElement()`](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement)
- [`append()`](https://developer.mozilla.org/en-US/docs/Web/API/ParentNode/append)
- [Element](https://developer.mozilla.org/en-US/docs/Web/API/Element)
- [`setInterval()`](https://developer.mozilla.org/en-US/docs/Web/API/WindowOrWorkerGlobalScope/setInterval) / [`clearInterval()`](https://developer.mozilla.org/en-US/docs/Web/API/WindowOrWorkerGlobalScope/clearInterval)
- [`hasAttribute()`](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttribute)
- [dataset](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOrForeignElement/dataset) / [`data-*`](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/data-*)
- [`remove()`](https://developer.mozilla.org/en-US/docs/Web/API/ChildNode/remove)

### Files

You only need to create & submit the JS file `build-brick-and-break.js` ; we're providing you the following file to download (click right and save link) & test locally:

- the HTML file [build-brick-and-break.html](./build-brick-and-break.html) to open in the browser, which includes:

  - the JS script running some code, and which will also allow to run yours
  - some CSS pre-styled classes: feel free to use those as they are, or modify them

### Expected result

You can see an example of the expected result [here](https://youtu.be/OjSP_7u9CZ4)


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

[Original subject version](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/build-brick-and-break-dom); source README Git blob `d90b848421c334e4b07bb5058ee8cafcaead0022`. No source peer-audit directory was present at the pinned subject root; this guide is not an audit.
