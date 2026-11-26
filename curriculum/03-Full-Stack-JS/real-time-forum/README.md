## real-time-forum

Remember the forum you did a while ago? Well it's time to make one even better also using JS, private messages, real time actions, live sharing video and live screen sharing too. Well, maybe not the last two. To get things straight there is a list below of what you will have to do.

### Objectives

On this project you will have to focus on a few points:

- Registration and Login
- Creation of posts
  - Commenting posts
- Private Messages

As you already did the first forum you can use part of the code, but not all of it. Your new forum will have five different parts:

- **SQLite**, in which you will store data, just like in the [previous forum](../forum/README.md#Communication)
- **Golang**, in which you will handle data and Websockets (Backend)
- **Javascript**, in which you will handle all the Frontend events and clients Websockets
- **HTML**, in which you will organize the elements of the page
- **CSS**, in which you will stylize the elements of the page

You will have only one HTML file, so every change of page you want to do, should be handled in the Javascript. This can be called having a [single page application](https://en.wikipedia.org/wiki/Single-page_application).

#### Registration and Login

To be able to use the new and upgraded forum users will have to register and login, otherwise they will only see the registration or login page. This is premium stuff. The registration and login process should take in consideration the following features:

- Users must be able to fill a register form to register into the forum. They will have to provide at least:
  - Nickname
  - Age
  - Gender
  - First Name
  - Last Name
  - E-mail
  - Password
- The user must be able to connect using either the nickname or the e-mail combined with the password.
- The user must be able to log out from any page on the forum.

#### Posts and Comments

This part is pretty similar to the first forum. Users must be able to:

- Create posts
  - Posts will have categories as in the first forum
- Create comments on the posts
- See posts in a feed display
  - See comments only if they click on a post

#### Private Messages

Users will be able to send private messages to each other, so you will need to create a chat, where it will exist :

- A section to show who is online/offline and able to talk to:

  - This section must be organized by the last message sent (just like discord). If the user is new and does not present messages you must organize it in alphabetic order.
  - The user must be able to send private messages to the users who are online.
  - This section must be visible at all times.

- A section that when clicked on the user that you want to send a message, reloads the past messages. Chats between users must:

  - Be visible, for this you will have to be able to see the previous messages that you had with the user
  - Reload the last 10 messages and when scrolled up to see more messages you must provide the user with 10 more, without spamming the scroll event. **Do not forget what you learned!! (`Throttle`, `Debounce`)**

- Messages must have a specific format:
  - A **`date`** that shows when the message was sent
  - The **`user name`**, that identifies the user that sent the message

As it is expected, the messages should work in real time, in other words, if a user sends a message, the other user should receive the notification of the new message without refreshing the page. Again this is possible through the usage of WebSockets in backend and frontend.

### Allowed Packages

- All [standard go](https://golang.org/pkg/) packages are allowed.
- [Gorilla websocket](https://pkg.go.dev/github.com/gorilla/websocket)
- [sqlite3](https://github.com/mattn/go-sqlite3)
- [bcrypt](https://pkg.go.dev/golang.org/x/crypto/bcrypt)
- [gofrs/uuid](https://github.com/gofrs/uuid) or [google/uuid](https://github.com/google/uuid)

> You must not use any frontend libraries or frameworks like React, Angular, Vue etc.

This project will help you learn about:

- The basics of web :
  - HTML
  - HTTP
  - [Sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#session-management-waf-protections) and [cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies)
  - CSS
  - Backend and Frontend
  - DOM
- [Go routines](https://golangbot.com/goroutines/)
- [Go channels](https://medium.com/rungo/anatomy-of-channels-in-go-concurrency-in-go-1ec336086adb)
- [WebSockets](https://en.wikipedia.org/wiki/WebSocket):
  - Go Websockets
  - JS Websockets
- SQL language
  - Manipulation of databases

---

## Reconstruction learning guide

> Editorial learning supplement only. The original 01edu specification above and its [peer audit](./audit/README.md) are preserved; this is not a project solution or a change to grading rules.

### Prerequisites

Complete the JavaScript Piscine (DOM, forms, events, asynchronous HTTP requests and client-side navigation), Go HTTP fundamentals, SQL/SQLite basics and authentication/session concepts. The original project explicitly builds on the earlier [Go Forum](../../01-Imperative-Go/forum/README.md); study its posts, comments, categories and persistence before extending it with real-time behavior.

### Skills, Tech Stack & Concepts

- **Required stack:** Go backend, SQLite storage, WebSockets, vanilla JavaScript frontend, HTML and CSS. The original requires **a single HTML file**, with navigation handled through JavaScript. React, Angular, Vue and comparable frontend frameworks/libraries are prohibited.
- **Permitted Go dependencies:** Standard packages; Gorilla WebSocket; the listed SQLite, bcrypt and UUID packages. Check exact imports against the preserved original Allowed Packages section.
- **System concepts:** Password hashing, authenticated sessions/cookies, user input validation, posts/categories/comments, Go goroutines/channels, WebSocket connection lifecycle, server-side authorization, online presence, chat history pagination, throttle/debounce and DOM state updates.
- **Original UI/data contracts:** Registration includes nickname, age, gender, first name, last name, email and password. Login accepts **nickname OR email** with password; logout works on every in-app view. Posts have categories, with comments shown on opening a post. A permanently available chat sidebar shows user online/offline states and orders known conversations by most recent message; users with no messages follow alphabetical ordering.

### Suggested implementation milestones

1. Inspect [Go Forum](../../01-Imperative-Go/forum/README.md) and its [peer audit](../../01-Imperative-Go/forum/audit/README.md). Design a minimal schema for users, sessions, post categories, comments, conversation participants and chat messages.
2. Implement registration with all required fields, validation, password hashing and login by nickname **or** email. Authenticate protected HTTP and WebSocket routes and support logout from any JavaScript-rendered view.
3. Create the one-HTML-file vanilla JS navigation, post feed, category-aware post creation and comments displayed when a post is opened.
4. Add a Go WebSocket hub/session model, authenticated private messages and the always-visible online/offline user list. Keep per-conversation message ordering deterministic and private to participants.
5. Load the most recent **10** messages when opening a chat, then fetch **10 more** on upward scrolling with throttling/debouncing and stable pagination across new incoming messages. Show the sender's username and message date, and deliver incoming messages and notifications without a page refresh.
6. Execute the [official peer audit](./audit/README.md) with two separate signed-in users/browsers. Record authentication, persistence, message ordering, pagination and disconnect/reconnect tests.

### Independent test matrix

- [ ] Anonymous users cannot access the forum. Valid registration requires all seven specified fields; invalid or unregistered accounts cannot log in.
- [ ] Registered users authenticate with **either** nickname/password or email/password and can log out from any view; expired sessions deny WebSocket access.
- [ ] Posts and category assignments persist; comments are accessible by opening the corresponding post.
- [ ] Two browser sessions using different users see live presence and private messages with **sender name and date**, without refreshing; third-party users cannot read another pair's conversation.
- [ ] Online/offline sidebar remains visible. Recent conversation activity controls ordering; previously unmessaged users use alphabetical order.
- [ ] Opening a chat displays the last **10** messages; upward scroll loads **exactly 10 more** per request without duplicate items or repeated request bursts. Test histories of 0, 1, 10, 11, 20, 21 and more messages.
- [ ] Check allowed Go packages and no client-side frameworks, and verify the app runs from one HTML file while using JavaScript view transitions.

### Source and dependency caveats

The historical statement's `../forum/README.md#Communication` relative link no longer resolves after the reconstructed tracks were separated. The actual prerequisite exists at [Imperative Go / Forum](../../01-Imperative-Go/forum/README.md); preserve the original link text above and use this editorial cross-track link for navigation.

The original introductory line jokes about live video/screen sharing and explicitly retracts both; these are **not required features**. User profiles and image attachments are bonuses in the peer audit, not mandatory. The **Typing in Progress** extension is separate and should follow successful real-time messaging.

### Learning Resources

- [MDN WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [Go net/http](https://pkg.go.dev/net/http)
- [Gorilla WebSocket documentation](https://pkg.go.dev/github.com/gorilla/websocket)
- [SQLite documentation](https://www.sqlite.org/docs.html)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [MDN throttle/debounce overview](https://developer.mozilla.org/en-US/docs/Glossary/Debounce)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Full Stack JS projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
