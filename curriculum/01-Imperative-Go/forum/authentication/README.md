## authentication

### Objectives

The goal of this project is to implement, into your forum, new ways of authentication. You have to be able to register and to login using at least Google and Github authentication tools.

Some examples of authentication means are:

- Facebook
- GitHub
- Google

### Instructions

- Your project must have implemented at least the two authentication examples given.
- Your project must be written in **Go**.
- The code must respect the [**good practices**](../../good-practices/README.md).

### Allowed packages

- All [standard go](https://golang.org/pkg/) packages are allowed.
- [sqlite3](https://github.com/mattn/go-sqlite3)
- [bcrypt](https://pkg.go.dev/golang.org/x/crypto/bcrypt)
- [gofrs/uuid](https://github.com/gofrs/uuid) or [google/uuid](https://github.com/google/uuid)

This project will help you learn about:

- [Sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#session-management-waf-protections) and [cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies)
- Protecting routes

---

## Reconstruction learning guide

> Editorial supplement only: the original 01edu instructions above and the [unaltered peer audit](./audit/README.md) remain authoritative. This guide records prerequisites, engineering implications and independent verification, not a reference implementation.

### Skills, Tech Stack & Concepts

- **Estimated level:** Intermediate identity integration (editorial).
- **Tech stack:** Go and source-allowed packages, SQLite, HTML/CSS, HTTP, Git and tools explicitly required by this source extension.
- **Prerequisites:** Working Forum registration/login, session handling and persistence, HTTP redirects, third-party identity basics.
- **Core concepts:** OAuth 2.0 authorization flows, state parameters, callback verification, Google and GitHub identity providers, mapping external identities to local accounts, safe login and logout.

### Suggested implementation milestones

Register applications with the two mandated providers; securely handle redirect/callback and account mapping; integrate both identities with the existing Forum sessions and permissions; test duplicate account/identity associations.

### Independent tests and audit cases

Successful login with both GitHub and Google; posts authored via third-party identities remain visible; logout invalidates session; duplicate sign-up is handled; missing/invalid credentials and callback errors show deliberate error messages.

### Requirement and security interpretation

This is an optional extension to the original Forum, but within this extension **both GitHub and Google** authentication are mandatory according to the source and audit. Protect secrets and validate OAuth state; do not commit credentials.

### Learning Resources

- [GitHub OAuth apps](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps)
- [Google OAuth overview](https://developers.google.com/identity/protocols/oauth2)
- [OWASP OAuth Security](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html)
- [Go net/http](https://pkg.go.dev/net/http)
- [Original good-practices requirements](../../good-practices/README.md)
