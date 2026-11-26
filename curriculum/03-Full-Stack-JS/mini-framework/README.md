## mini-framework

Now that you have already used a framework of your choice, you must now implement some features on a framework of your own. That's right, you are going to create a framework.

Be aware that a framework is different from a library. When you call a method from a library, you are in control. But with a framework, the control is inverted: the framework calls you.

### Objectives

Your framework should implement:

- Abstracting the DOM
- Routing System
- State Management
- Event Handling

You will also need to make a [todoMVC](http://todomvc.com/) project using your framework.

### Instructions

You must create documentation for your framework, so that users (auditors) are able to understand and know how to use your framework without experiencing any awkwardness.

Your framework will be tested by using it, like you previously have used one, in the social network project. So the user has to be presented to a folder structure that allows him to run the app from the root of that folder structure. The user testing your framework will have to implement some simple code in order to test the features described below.

> You are not allowed to use any framework/library like `React`, `Angular`, `Vue` and similar to create your own framework.

#### Documentation

By documentation we mean, the explaining of how does the framework works and how to work with it, for example: how to create a div, how to add an event to a button, etc. A new user of your framework, after reading the documentation has to be able to use it without too much guessing work.

So for this you will have to create a [markdown](https://www.markdownguide.org/getting-started/) file, in which will have to contain:

- Explanation on the features of your framework
- Code examples and explanations on how to:
  - Create an element
  - Create an event
  - Nest elements
  - Add attributes to an element
- Explanation on why things work the way they work

#### Abstracting the DOM

You will have to implement a way to handle the DOM. The DOM can be seen as a big object, like in the example below:

```html
<html>
  <div class="nameSubm">
    <input type="text" placeholder="Insert Name" />
    <input type="submit" placeholder="Submit" />
  </div>
</html>
```

The HTML above can be written as:

```json
{
  "tag": "html",
  "attrs": {},
  "children": [
    {
      "tag": "div",
      "attrs": {
        "class": "nameSubm"
      },
      "children": [
        {
          "tag": "input",
          "attrs": {
            "type": "text",
            "placeholder": "Insert Name"
          }
        },
        {
          "tag": "input",
          "attrs": {
            "type": "submit",
            "placeholder": "Submit"
          }
        }
      ]
    }
  ]
}
```

With this in mind you can manipulate the DOM more easily in JS. And that is what you will do using a method. Here are some methods you can use:

- [Virtual DOM](https://bitsofco.de/understanding-the-virtual-dom/) - Using a second DOM with the wanted changes, to compare with the real DOM and change just what is needed
- [Data Binding](https://docs.microsoft.com/en-us/dotnet/desktop-wpf/data/data-binding-overview?redirectedfrom=MSDN) - binds together two data sources and keeps them synchronized
- [Templating](https://medium.com/@BuildMySite1/javascript-templating-what-is-templating-7ff49d97db6b) - refers to the client side data binding method implemented with the JavaScript language.

There are a lot of ways to achieve this. Above are just some examples, what matters is that the DOM must respond to certain actions of the user.

You have to take into account the events, children and attributes of each element of the DOM.

---

#### Routing System

Routing in this case refers to the synchronization of the state of the app with the URL. In other words you will have to develop a simple way to change the URL through actions of the user that will also change the state (explained in the next topic).

---

#### State Management

The state of an app can be seen as the outcome of all the actions that the user has taken since the page loaded. In other words, if a user clicks on a button to execute an action, the state should then change.\
What you will need to do is to implement a way to handle this state. Remember that multiple pages may need to interact with the same state, so you need to find a way to let the state be reachable at every time.

---

#### Event Handling

You will also have to implement a way to handle the events triggered by the user, like: scrolling, clicking, certain keybindings, etc.... Note that this new way of handling events must be different from the `addEventListener()` method that already exists.

---

#### TodoMVC

A todoMVC project consists of creating a [webpage](https://todomvc.com/examples/react/dist/) (this example is written in React) with the same elements present in the example, so we advise you to test it around first. You have to make your todoMVC project, a functional copy of the examples given in the links above, but using your framework.\
Be aware that every thing that we can't visually see has to be present too (IDs, classes, etc.).

This project will help you learn about:

- Web Development
  - JS
  - HTML
  - CSS
- Frameworks
- Documentation
- DOM
- Routing
- State of an Application
- Event Handling

---

## Reconstruction learning guide

> Editorial learning and audit supplement. The original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged; this is not a reference implementation.

### Prerequisites

JavaScript closures, modules, arrays and objects, DOM manipulation, HTML/CSS, browser events, URL/history routing and client-side application state. The [Social Network](../social-network/README.md) project provides experience **using** a framework; Mini Framework now asks you to build one yourself, not embed an existing framework.

### Skills, Tech Stack & Concepts

- **Required implementation:** Create your own framework with DOM abstraction, a routing system, shared state management and custom event handling. The subject **prohibits React, Angular, Vue and comparable libraries/frameworks as implementation dependencies**.
- **Core engineering:** Element creation, nested children, attributes and class IDs; incremental DOM updates or another deliberate abstraction; event registration/delegation; URL-to-view synchronization; observable shared state and predictable re-renders.
- **Deliverables:** Markdown user documentation with explanation and code examples for creating/nesting elements, attributes and events, plus a functional **TodoMVC built with your framework**. The benchmark implementation's DOM structure, classes and IDs matter, not just its appearance.

### Suggested implementation milestones

1. Define a minimal, documented API for element creation, nested children, attributes, events, state and route transitions. Decide what controls DOM updates and keep rendering deterministic.
2. Implement the DOM abstraction; verify node creation, nesting, event binding and updates without delegating the framework to React/Vue/Angular or a similar library.
3. Add URL-aware routing with browser history/back-forward behavior and shared state that updates relevant views. Expose an event API higher level than calling `addEventListener()` directly in application code.
4. Write Markdown examples showing every required primitive and explain why they work. Ensure an auditor can install/run the framework and its example from the project root.
5. Build TodoMVC with create, toggle, delete, edit-on-double-click, active/completed filtering, clear completed, remaining counter, route URL updates and correct CSS classes/IDs.
6. Compare functionality, DOM inspection and performance with the [official TodoMVC reference](https://todomvc.com/), and execute the [original audit](./audit/README.md).

### Independent test matrix

- [ ] No React/Vue/Angular or comparable framework/library is used to implement the framework; its own API controls DOM updates, events, state and routes.
- [ ] Docs are Markdown and explain creation, attributes, event binding, nesting and the framework's operating model with working code examples.
- [ ] TodoMVC contains expected visible components **and** correct DOM classes/IDs, verifiable via DevTools.
- [ ] Add, toggle, delete and **double-click edit** work; footer visibility and remaining-count behavior match TodoMVC.
- [ ] Active shows unchecked items, Completed shows checked items; Clear Completed deletes checked items only and updates the list/counter.
- [ ] Filtering modifies the URL consistently; browser back/forward returns the correct route and filtered view.
- [ ] Stress-test state changes, duplicate event bindings, empty lists and predictable cleanup without stale listeners.

### Source and dependency caveats

The source's opening statement references **prior experience using a framework** (Social Network), but its actual implementation prohibits using a prebuilt framework *inside* Mini Framework. Its source allows several possible DOM abstraction strategies: virtual DOM, data binding and templating are **examples, not requirements to implement all three**. The TodoMVC must match behavior and hidden DOM attributes as well as visible UI.

The [Bomberman DOM](../bomberman-dom/README.md) project explicitly depends on the custom Mini Framework you build here, so the API should remain usable for animation, event binding and complex state transitions.

### Learning Resources

- [MDN Document Object Model](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)
- [MDN History API](https://developer.mozilla.org/en-US/docs/Web/API/History_API)
- [MDN EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget)
- [MDN JavaScript closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures)
- [TodoMVC](https://todomvc.com/)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Full Stack JS projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
