## ascii-art-web

### Objectives

Ascii-art-web consists in creating and running a server, in which it will be possible to use a web **GUI** (graphical user interface) version of your last project, [ascii-art](../ascii-art).

Your webpage must allow the use of the different banners:

- [shadow](../ascii-art/shadow.txt)
- [standard](../ascii-art/standard.txt)
- [thinkertoy](../ascii-art/thinkertoy.txt)

Implement the following HTTP endpoints:

1. GET `/`: Sends HTML response, the main page.\
   1.1. GET Tip: [go templates](https://golang.org/pkg/html/template/) to receive and display data from the server.

2. POST `/ascii-art`: that sends data (text and specified banner) to the Go server.\
   2.1. POST Tip: use form and other types of [tags](https://developer.mozilla.org/en-US/docs/Web/HTML/Element) to make the post request.

The way you display the result from the POST is up to you. What we recommend are one of the following :

- Display the result in the route `/ascii-art` after the POST is completed. So going from the home page to another page.
- Or display the result of the POST in the home page. This way appending the results in the home page.

The main page must have:

- a text input field
- radio buttons, select object or another method to switch between banners
- a button that sends a POST request to '/ascii-art' and displays the result on the page.

### HTTP status code

Your endpoints must return appropriate HTTP status codes.

- 200 OK, if everything went without errors.
- 404 Not Found, if nothing is found, for example templates or banners.
- 400 Bad Request, for incorrect requests.
- 500 Internal Server Error, for unhandled errors.

## Markdown

In the root project directory create a `README.MD` file with the following sections and contents:

- Description
- Authors
- Usage: how to run
- Implementation details: algorithm

### Instructions

- HTTP server must be written in **Go**.
- HTML templates must be in the project root directory _templates_.
- The code must respect the [good practices](../good-practices/README.md).

### Allowed packages

- Only the [standard go](https://golang.org/pkg/) packages are allowed

### Usage

- [Here's an example](http://patorjk.com/software/taag/#p=display&f=Graffiti&t=Type%20Something%20).

---

## Reconstruction learning guide

> **Editorial supplement:** the original 01edu statement above and [original peer audit](./audit/README.md) remain intact. This section is not an implementation solution or a replacement for original evaluation criteria.

### Skills, Tech Stack & Concepts

- **Estimated level:** Intermediate Go web project (editorial).
- **Tech stack:** Go, only source-permitted Go packages, HTML and CSS where applicable, shell and Docker when explicitly required.
- **Prerequisites:** Complete `ascii-art` and banner loading; understand Go functions, file errors, HTTP request methods, HTML and forms.
- **Core engineering concepts:** `net/http` routing, GET and POST semantics, form decoding, `html/template`, HTML escaping, reusable renderer services and HTTP status/error paths.

### Implementation milestones

Reuse the original banner renderer as a pure function; serve an HTML form on GET `/`; process text and banner on POST `/ascii-art`; render output without losing whitespace; return accurate status codes.

### Independent validation and edge cases

GET `/` returns HTML and usable controls; valid POST returns matching `standard`, `shadow` and `thinkertoy` renderings; malformed form returns 400; unavailable assets return 404 where specified; unexpected server errors return 500; unsupported methods are handled deliberately.

Use the original audit for the final acceptance checklist. Validate all existing behavior after adding optional extensions; do not assume a bonus feature changes the base project's required HTTP contract.

### Learning Resources

- [Go net/http](https://pkg.go.dev/net/http)
- [Go html/template](https://pkg.go.dev/html/template)
- [Go httptest](https://pkg.go.dev/net/http/httptest)
- [Go testing tutorial](https://go.dev/doc/tutorial/add-a-test)
- [Official 01edu good practices](../good-practices/README.md)

---

**Navigation:** [↑ Imperative Go projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
