## Call it

> Brainpower mode

### Context

Congrats! You created the very first base for your entity and you witnessed its appearance in the Digital
World - your browser.. However, it is still a tiny seed of the marvelous thing it could become. Be patient;
there's still a bit of work to do.

### Directions

First of all, instead of writing down what things are _(you're not writing down on your hand the word 'hand',
are you?)_, we're going to identify them semantically with the very practical [id
attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/id). This `id` has to be a **unique**
identifier on your webpage, allowing you to target your element when needed. You can compare it to your name and
surname; this is what identifies you to other people, and if someone's calling you by your name, you answer.

### Instructions

So let's identify the 3 elements we have so far: in each section, remove the text content from inside the tag
and set it as the value of the `id` attribute of the corresponding `section` text.

**Run your code in the editor preview:** \
you don't see _anything_? Don't freak out! \
Inspect the HTML that has been created with your
[browser inspector tool](https://developer.mozilla.org/en-US/docs/Learn/Common_questions/What_are_browser_developer_tools),
and if you done it correctly, you should see the 3 sections inside the `body` with the `id` attribute set in
your HTML structure.

### Code examples

To set the `id` of a `div` tag to `"my-lil-div"`:

```html
<div id="my-lil-div"></div>
```

### Notions

- [`id` attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/id)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`the-skeleton`](../the-skeleton/README.md).

## Skills, Tech Stack & Concepts

HTML, CSS and JavaScript in the browser. **Focus:** Identify elements with `id`. The `id` global attribute as a unique identifier, and inspecting the DOM with browser developer tools.

### Implementation milestones

1. Copy your previous code.
2. Move each section's text into its `id` attribute and leave the sections empty.
3. Inspect the page to confirm the three `id`s.

### Independent test matrix

- [ ] Each section has the right unique `id` and no text.
- [ ] No two elements share an `id`.

### Original audit and source boundaries

The official subject has no public peer-audit file; AI.GO exercises are checked by the platform's code editor. Use the exact variable, function, `id`, class and file names from the statement. Use AI tools to understand concepts, not to produce the answer.

## Learning Resources

- [MDN — `id` attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/id)
- [MDN — What are browser developer tools?](https://developer.mozilla.org/en-US/docs/Learn/Common_questions/Tools_and_setup/What_are_browser_developer_tools)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/AI.GO/call-it); original Git blob `d08b7454b7739c2d99fce3cec8b0894745bdf179`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [AI.GO Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
