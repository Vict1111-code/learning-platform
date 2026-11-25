## App image

### Objectives

For this optional, `cross platform app image`, you will have to implement a desktop app using [Electron](https://www.electronjs.org/):

This desktop app should have as principle objective the creation of a messenger, just like facebook or discord. It should be able to run in multiple platforms : windows, linux and macOS.

You will have to create:

- A way to see which users are online (able to talk)
- A way to notify the user whenever he/she receives a message
- A real time communication between the users that are chatting
- A section for emojis, where users can send to each other
- An offline possibility here you can see all messages from all users, but can not send messages to them or receive. You must inform the user that he/she is offline/online
- A search engine to search for a messages

We encourage you to add any other additional features that you find relevant.

### Instructions

You must use a method of authentication for the app.

To be able for the users to use the app you must create a login form, the user should provide:

- Email
- Password

If the user does not present a registration, then the app should redirect to the social network website (mandatory project) so that the user can register himself.

When the user logs in or registers he should stay logged in until he/she chooses a logout option that should be available at all times. Even when the user exits the app and opens it again it should continue logged in until the [session](https://www.electronjs.org/docs/api/session) expires (the time limit is up to you to decide) or the user decides to logout.

#### Websocket

The use of websocket must be present in this project:

- You must be able to send messages in real time just like the [mandatory project](https://public.01-edu.org/subjects/social-network/), you should be able to send chat messages using the website as an user, to the desktop app as another user.
- To see the status of a user, whenever a user goes online/offline the status must change automatically, in real time. So when a user goes offline all the followers must be able to see that the user went offline and its not available to talk. The same happens when the user goes online, all followers must see that he/she is online.

---

#### Offline

If the internet connection goes down or the user does not have internet, the app should warn the user that there is no connection by displaying a message to say so. The offline mode allows the user to view all the messages sent, but if the user tries to send a message it should display the same error message as the first one.

Here's a tip [offline/online](https://www.electronjs.org/docs/tutorial/online-offline-events)

The code must respect the [**good practices**](https://public.01-edu.org/subjects/good-practices/).

---

#### Search

The search should be interactive, in other words, the results should be displaying as you write, not needing a button for you to click.

This project will help you learn about:

- Data manipulation and local storage
- Authentication
- Desktop Applications:
  - [Electron](https://www.electronjs.org/docs)
- Websocket

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu statement and [canonical peer audit](./audit/README.md) remain unchanged. This is a learning and test plan, not a desktop application implementation.

### Prerequisites

Complete the mandatory [Social Network](../README.md) backend and website first. Understand Electron main/renderer processes, authenticated session persistence, secure IPC boundaries, WebSocket lifecycle, local caching, connectivity detection and application packaging on Windows, Linux and macOS.

### Skills, Tech Stack & Concepts

- **Required stack:** Electron desktop application interoperating with the existing Go/SQLite Social Network service. The project does **not** replace the original web application, Go backend, or its authorization rules.
- **Core features:** Email/password desktop login; website registration redirect; persistent session until logout or expiry; online/offline roster; instantaneous website↔desktop WebSocket private messages and presence; emoji messages; offline read-only messages; live interactive message search.
- **Cross-platform:** Deliver packages that install and operate on **Windows, Linux and macOS**; the peer audit explicitly tests Windows and macOS virtual machines in addition to desktop behavior.
- **Security:** Protect session material, constrain renderer privileges, avoid unrestricted Node exposure to remote pages, validate IPC messages, and enforce server-side chat permissions. These are engineering safeguards, not substitute grading requirements.

### Suggested implementation milestones

1. **Service contract:** Reuse existing Social Network login/session semantics, permitted contacts, chat history and authenticated WebSocket channels. Confirm browser and desktop users can communicate with each other.
2. **Electron shell and account state:** Implement an email/password login, redirect unregistered users to website signup, maintain a valid session between process restarts, clear it on explicit logout, and handle invalid credentials and session expiry.
3. **Real-time messaging:** Display connected contacts and live online/offline status; send and receive private messages and emojis across both the website and desktop, with sender privacy enforced by the backend. Include message notifications and recover from socket reconnections.
4. **Offline mode:** Cache legitimately retrieved conversations for read-only access. When network is lost, show an offline warning, display available cached messages, and reject attempts to send while disconnected; refresh state after reconnecting.
5. **Search:** Build interactive as-you-type message search over the user's permitted conversation history with stable results, minimal UI latency and empty-result handling. Search operators are **bonus**, not mandatory.
6. **Cross-platform delivery and audit:** Package/install on Linux, Windows and macOS and run the [peer audit](./audit/README.md), including Windows/macOS VM checks, session persistence, presence, browser↔desktop messaging, offline errors and search.

### Independent test matrix

- [ ] Desktop login accepts **email and password**; signup sends an unregistered person to the existing social-network website; wrong credentials cannot establish a session.
- [ ] Closing/reopening retains an unexpired login; explicit logout or session expiry requires fresh authentication on next launch.
- [ ] Two different users, one in website and one in desktop, can exchange permitted private messages with emojis **in real time**, without refreshing either interface.
- [ ] Website logout/login changes other users' online/offline display in real time; chat messages reach only authorized recipients, not unintended users.
- [ ] Disconnect the machine: existing cached messages remain readable while new messages cannot be sent or received, and a clear warning is displayed. Restore connectivity and verify recovery.
- [ ] Message search reacts **as the user types**, returns the matching message and respects conversation ownership. Operator-based or numeric comparison search is optional bonus behavior.
- [ ] Install and repeat core behavior on Windows, Linux and macOS; document VM and packaging limitations honestly rather than claiming untested compatibility.
- [ ] Security review: no raw passwords persist on disk, renderer cannot bypass backend permissions, and session handling is consistent with the original project.

### Source and dependency caveats

The source calls this an **optional** Social Network extension. It requires interoperability with that project's website and services; an isolated demo Electron chat with mock users does not meet the audit. Offline behavior means **read existing messages, do not send/receive**, not an offline message delivery queue. Login persistence lasts until logout **or session expiry**, not forever. Distinct win/macOS virtual-machine checks are present in the original peer audit.

The original resource `https://www.electronjs.org/docs/api/session` may reflect an older docs route; do not rewrite it in historical source text. Current official documentation is provided below.

### Learning Resources

- [Electron introduction](https://www.electronjs.org/docs/latest/)
- [Electron session API](https://www.electronjs.org/docs/latest/api/session)
- [Electron security checklist](https://www.electronjs.org/docs/latest/tutorial/security)
- [Electron online/offline detection](https://www.electronjs.org/docs/latest/tutorial/online-offline-events)
- [Electron packaging](https://www.electronjs.org/docs/latest/tutorial/application-distribution)
- [MDN WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [Original peer audit](./audit/README.md)
