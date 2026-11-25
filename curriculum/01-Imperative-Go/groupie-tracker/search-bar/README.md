## groupie-tracker-search-bar

### Objectives

You must follow the same [principles](../README.md) as the first subject.

Groupie tracker search bar consists of creating a functional program that searches, inside your website, for a specific text input.
So the focus of this project is to create a way for the client to search a member or artist or any other attribute in the data system you made.

- The program should handle at least these search cases :
  - artist/band name
  - members
  - locations
  - first album date
  - creation date
- The program must handle search input as case-insensitive.
- The search bar must have typing suggestions as you write.
  - The search bar must identify and display in each suggestion the individual type of the search cases. (ex: Freddie Mercury -> member)
  - For example if you start writing `"phil"` it should appear as suggestions `Phil Collins - member` and `Phil Collins - artist/band`. This is just an example of a display.

### Example

Lets imagine you have created a card system to display the band data. The user can directly search for the band he needs. Here is an example:

- While the user is typing for the member he desires to see, the search bar gives the suggestion of all the possible options.

![image](searchExample.png)

### Instructions

- The program must be written in **Go**.
- The code must respect the [**good practices**](../../good-practices/README.md).

### Allowed packages

- Only the [standard Go](https://golang.org/pkg/) packages are allowed

This project will help you learn about :

- Manipulation, display and storage of data.
- HTML.
- [Events](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/) creation and display.
- JSON files and format.

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu task above and its [peer audit](./audit/README.md) remain unchanged. This guide does not replace the official specification or assume a working external API.

### Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate search and indexing (editorial).
- **Tech stack:** Go, source-permitted Go libraries, HTML/CSS and browser facilities as required; optional third-party map/geocoding service only where the original subject allows it.
- **Prerequisites:** Groupie Tracker data joins; Go strings, normalization, list filtering and browser input events.
- **Core concepts:** Case-insensitive queries, searchable fields across artists/members/places/dates, type-labeled suggestions, multiple matching entities and empty-result handling.

### Implementation milestones

Build a normalized index from the supplied API data; preserve original display labels; search the five required field categories; attach suggestion categories to each result.

### Independent tests and audit considerations

Apply the original audit's Billie Joe/Japan/Scorpions/Phil Collins examples where source data is available; check mixed case, partial queries, duplicate names, whitespace and no results. Compare the original `audit/README.md` requirements without copying its example output as a hard-coded answer.

### Learning Resources

- [Go strings](https://pkg.go.dev/strings)
- [Go sort](https://pkg.go.dev/sort)
- [MDN forms](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms)
- [Original 01edu good practices](../../good-practices/README.md)
