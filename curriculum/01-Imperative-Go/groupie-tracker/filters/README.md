## groupie-tracker-filters

### Objectives

You must follow the same [principles](../README.md) as the first subject.

- Groupie Tracker Filters consists on letting the user filter the artists/bands that will be shown.

- Your project must incorporate at least these four filters:

  - filter by creation date
  - filter by first album date
  - filter by number of members
  - filter by locations of concerts

- Your filters must be of at least these two types:
  - a range filter (filters the results between two values)
  - a check box filter (filters the results by one or multiple selection)

### Example

Here is an example of both types of filters:

![image](filters_example.png).

### Hints

- You have to pay attention to the locations. For example Seattle, Washington, USA **is part of** Washington, USA.

### Instructions

- The backend must be written in **Go**.
- You must handle website errors.
- The code must respect the [good practices](../../good-practices/README.md)
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- Only the [standard Go](https://golang.org/pkg/) packages are allowed.

This project will help you learn about:

- Manipulation, display and storage of data
- Event creation and display
- JSON files and format
- Go routines

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu task above and its [peer audit](./audit/README.md) remain unchanged. This guide does not replace the official specification or assume a working external API.

### Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate query/filter design (editorial).
- **Tech stack:** Go, source-permitted Go libraries, HTML/CSS and browser facilities as required; optional third-party map/geocoding service only where the original subject allows it.
- **Prerequisites:** Base Groupie Tracker, structured date/artist fields, form submission and comparison operators.
- **Core concepts:** Range and checkbox controls, creation-date and first-album periods, member counts, location membership, combining filter predicates and repeatable results.

### Implementation milestones

Normalize source dates/locations; implement distinct range and checkbox filters; combine multiple selected conditions consistently; keep input state after filtering.

### Independent tests and audit considerations

Recheck the source audit's creation-year, first-album, member-size and place scenarios; include inclusive boundaries, unset filters, reversed range and multiple selections. Compare the original `audit/README.md` requirements without copying its example output as a hard-coded answer.

### Learning Resources

- [Go time](https://pkg.go.dev/time)
- [Go sort](https://pkg.go.dev/sort)
- [MDN checkbox](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input/checkbox)
- [Original 01edu good practices](../../good-practices/README.md)
