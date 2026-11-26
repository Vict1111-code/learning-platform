## groupie-tracker

### Objectives

Groupie Trackers consists of receiving a given API and manipulating the data contained in it in order to create a website displaying the information.

- You will be given an [API](https://groupietrackers.herokuapp.com/api), that is made up of four parts:

  1. `artists`: Contains information about some bands and artists like their name(s), image, in which year they began their activity, the date of their first album and the members.

  2. `locations`: Contains their last and/or upcoming concert locations.

  3. `dates`: Contains their last and/or upcoming concert dates.

  4. `relation`: Links the data of all the other parts, `artists`, `dates` and `locations`.

- Given all this, you should build a user-friendly website where you can display the band's info through several data visualizations (examples : blocks, cards, tables, lists, pages, graphics, etc). It is up to you to decide how you will display it.

- This project also focuses on the creation and visualization of events/actions.

  - The event/action you need to implement is a client call to the server (client-server). We can say that it is a feature of your choice that needs to trigger an action. This action necessitates communication with the server in order to receive information ([request-response](https://en.wikipedia.org/wiki/Request%E2%80%93response)).
  - An event consists of a system that responds to some kind of action triggered by the client, time, or any other factor.

### Instructions

- The backend must be written in **Go**.
- The website and server cannot crash at any time.
- All the pages must work correctly, and you must take care of any errors.
- The code must respect the [**good practices**](../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- Only the [standard Go](https://golang.org/pkg/) packages are allowed.

### Usage

- You can see an example of a RESTful API [here](https://rickandmortyapi.com/)

This project will help you learn about:

- Manipulation and storage of data.
- [JSON](https://www.json.org/json-en.html) files and format.
- HTML.
- Event creation and visualization.
- [Client-server](https://developer.mozilla.org/en-US/docs/Learn/Server-side/First_steps/Client-Server_overview).

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu task above and its [peer audit](./audit/README.md) remain unchanged. This guide does not replace the official specification or assume a working external API.

### Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial).
- **Tech stack:** Go, source-permitted Go libraries, HTML/CSS and browser facilities as required; optional third-party map/geocoding service only where the original subject allows it.
- **Prerequisites:** Go Piscine, HTTP and HTML templates from ASCII Art Web, maps, structs, slices, JSON decoding, and error handling.
- **Core concepts:** Fetching all four supplied API resources (`artists`, `locations`, `dates`, `relation`), mapping their relationships by IDs, rendering usable pages, client-to-server events and resilient networking.

### Implementation milestones

Inspect resource schemas and nested relation URLs; define domain types; fetch and validate each resource; join by artist ID; render safe templates and add a client action that invokes a Go handler.

### Independent tests and audit considerations

Use the original audit's named artists, album dates, members and concert locations as dataset-dependent checks. Separately test malformed JSON, unknown IDs, API timeouts, bad status responses and HTML rendering. Compare the original `audit/README.md` requirements without copying its example output as a hard-coded answer.

### Learning Resources

- [Go net/http](https://pkg.go.dev/net/http)
- [Go encoding/json](https://pkg.go.dev/encoding/json)
- [Go html/template](https://pkg.go.dev/html/template)
- [Go httptest](https://pkg.go.dev/net/http/httptest)
- [Original 01edu good practices](../good-practices/README.md)

### Historical API availability warning

The official subject links to `https://groupietrackers.herokuapp.com/api`. An attempt to retrieve that endpoint and `/api/artists` on 2026-11-05 did **not** succeed in the verification environment. This is **not proof of permanent shutdown**; do not replace the authoritative API contract with a guessed mirror. The formerly referenced `01-edu/groupietrackers-api` GitHub URL currently returns 404 and must **not** be presented as an accessible source repository. The [official 01edu Groupie Tracker subject](https://github.com/01-edu/public/blob/master/subjects/groupie-tracker/README.md) still specifies the four endpoint families (`artists`, `locations`, `dates`, `relation`), but no substitute server or complete original dataset has been deployed or verified in this reconstruction. API-dependent audit examples require the expected historic dataset; report fixture or data mismatches rather than silently altering the original tests.

---

**Navigation:** [↑ Imperative Go projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
