## groupie-tracker-visualizations

### Objectives

You must follow the same [principles](../README.md) as the first subject.

Groupie tracker visualizations consists of manipulating the data coming from the API and displaying it in the most presentable way possible to you. The [_Schneiderman's 8 Golden Rules of Interface Design_](https://www.interaction-design.org/literature/article/shneiderman-s-eight-golden-rules-will-help-you-design-better-interfaces) must be followed:

- Strive for consistency
- Enable frequent users to use shortcuts
- Offer informative feedback
- Design dialogue to yield closure
- Offer simple error handling
- Permit easy reversal of actions
- Support internal locus of control
- Reduce short-term memory load

### Instructions

- Your project must contain **CSS**.
- The code must respect the [**good practices**](../../good-practices/README.md).
- We suggest you to search for the principles of a good website design.

This project will help you learn about:

- The basics of human-computer interface.
- The basics of CSS.
- Linking CSS and HTML.

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu task above and its [peer audit](./audit/README.md) remain unchanged. This guide does not replace the official specification or assume a working external API.

### Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate UI/data presentation (editorial).
- **Tech stack:** Go, source-permitted Go libraries, HTML/CSS and browser facilities as required; optional third-party map/geocoding service only where the original subject allows it.
- **Prerequisites:** Completed Groupie Tracker data model and server-side page rendering; CSS fundamentals.
- **Core concepts:** Presenting related artist and concert data clearly, responsive information hierarchy, consistency, interaction feedback, readable color contrast and an intentional 404 page.

### Implementation milestones

Map source data into cards/detail views, handle missing fields, add responsive layout and a user-facing error state; assess the interface using Shneiderman's eight rules.

### Independent tests and audit considerations

Check color contrast, keyboard/navigation behavior, mobile layout, unknown pages and HTTP 404 design, and retained access to all source API data. Compare the original `audit/README.md` requirements without copying its example output as a hard-coded answer.

### Learning Resources

- [W3C WAI tutorials](https://www.w3.org/WAI/tutorials/)
- [MDN CSS](https://developer.mozilla.org/en-US/docs/Web/CSS)
- [MDN responsive design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)
- [Original 01edu good practices](../../good-practices/README.md)
