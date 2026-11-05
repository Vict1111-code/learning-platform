## typing in progress

### Objectives

You must follow the same [principles](../README.md) as the first subject.

For this project you must create:

- A [Typing in progress](https://i.insider.com/56996788dd0895a06c8b460c?width=1100&format=jpeg&auto=webp) engine.

### Instructions

A typing in progress engine is a way that people can see that a user is typing in real time. Allowing you to see the other user is replying or sending a message.

The typing in progress engine must work in real time! This meaning that if you start typing to a certain user this user will be able to see that you are typing.

This engine must have/display:

- A websocket to establish the connection with both users
- An animation so that the user can see that you are typing, this animation should be smooth (no interruptions/janks) and just enough to draw attention for the user to see (user friendly)
- The name of the user that is typing
- Whenever the user stops typing or finishes the conversation, it should not display the animation, a short delay may optionally be added for better UX

To help with the display of the typing in progress you can take a look on the js [event](https://developer.mozilla.org/en-US/docs/Web/Events) list, mainly the **Keyboard events** and the **Focus events**

### Allowed Packages

- All [standard go](https://golang.org/pkg/) packages are allowed.
- [Gorilla websocket](https://pkg.go.dev/github.com/gorilla/websocket)
- [sqlite3](https://github.com/mattn/go-sqlite3)
- [bcrypt](https://pkg.go.dev/golang.org/x/crypto/bcrypt)
- [gofrs/uuid](https://github.com/gofrs/uuid) or [google/uuid](https://github.com/google/uuid)

This project will help you learn about:

- [Go routines](https://golangbot.com/goroutines/)
- [Go channels](https://medium.com/rungo/anatomy-of-channels-in-go-concurrency-in-go-1ec336086adb)
- [WebSockets](https://en.wikipedia.org/wiki/WebSocket):
  - Go Websockets
  - JS Websockets
- [Events](https://developer.mozilla.org/en-US/docs/Web/Events)

---

## Reconstruction learning guide

> Editorial learning supplement only. The original subject above and [peer audit](./audit/README.md) are unchanged; this guide does not override the source contract.

### Prerequisites

Complete [Real-Time Forum](../README.md) and its authenticated two-user private chat, Go WebSocket server and vanilla JavaScript client. Understand browser `input`, `keydown`, `keyup`, `blur` and `focus` events, connection lifecycle and lightweight UI animation.

### Skills, Tech Stack & Concepts

- **Required stack:** The same Go, SQLite, Gorilla WebSocket and plain JavaScript/CSS constraints as Real-Time Forum; reuse the existing authenticated WebSocket communication channel.
- **Concepts:** Ephemeral per-conversation presence events, typing start/stop transitions, optional idle delay, debounce and rate-limited event sending, correct sender/recipient routing, reconnect cleanup, accessible motion and animation performance.
- **Acceptance behavior:** When a user starts typing to a particular peer, **only that peer** should see a smooth, readable animation and the typist's **username** in real time. When the typist stops or finishes the conversation, the indicator disappears; a short idle delay is permitted.

### Suggested implementation milestones

1. Identify the authenticated sender and active conversation/recipient for each typing event; design small `typing-start` and `typing-stop` WebSocket messages independent from saved chat messages.
2. On keyboard or input changes, publish the typing-start event for the active recipient. Avoid transmitting every keystroke or the content typed; debounce or rate-limit presence changes.
3. On inactivity, empty input, message send, conversation switch, blur, logout or connection closure, send/derive a stop event and clear stale remote indicators. A short stop delay is optional.
4. Render a user-friendly animation with the **sender's visible username**, keeping DOM updates lightweight and the interface accessible with reduced-motion behavior where practical.
5. Repeat the [original two-browser peer audit](./audit/README.md) in both directions; test simultaneous typing, rapid focus changes, disconnects and reconnects.

### Independent test matrix

- [ ] Two separately authenticated browsers show the other user's typing animation **without reload** when either begins input.
- [ ] The indicator includes the actual typing user's name, remains smooth and clear, and doesn't jump or interrupt the chat layout.
- [ ] Stopping input removes the remote indicator after no more than a deliberately short optional delay; sending a message or leaving the conversation also clears it.
- [ ] Test sender A→B and B→A; a third user C must not see A→B private typing presence.
- [ ] Repeated input events must not flood the socket; rapid typing/idle/typing transitions must not leave a permanently stale indicator.
- [ ] Lost connection, logout, browser focus loss or switching conversations clears or expires the appropriate indicator; no new frontend frameworks are introduced.
- [ ] Dependencies remain within the original allowed Go packages.

### Source and dependency caveats

The source requires the typing engine to work with **both users'** real-time communication, not merely a local CSS animation. It permits a short delay before hiding, but does not require one. It does not require storing typing notifications in SQLite, exposing text being composed, or implementing a read-receipt system.

The original audit's “allowed packages” relative link points to `README.md` from within the audit directory and may be broken after moving files; retain that historical audit unchanged. The valid current parent instructions and allowed packages are in [Real-Time Forum](../README.md).

### Learning Resources

- [MDN WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [MDN input events](https://developer.mozilla.org/en-US/docs/Web/API/Element/input_event)
- [MDN keyboard events](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent)
- [MDN focus and blur](https://developer.mozilla.org/en-US/docs/Web/API/Element/blur_event)
- [MDN CSS animations](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_animations)
- [Gorilla WebSocket documentation](https://pkg.go.dev/github.com/gorilla/websocket)
- [Original peer audit](./audit/README.md)
