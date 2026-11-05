## forum-security

### Objectives

You must follow the same [principles](../README.md) as the first subject.

For this project you must take into account the security of your forum.

- You should implement a Hypertext Transfer Protocol Secure ([HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)) protocol :

  - Encrypted connection : for this you will have to generate an SSL certificate, you can think of this like a identity card for your website. You can create your certificates or use "Certificate Authorities"(CA's)

  - We recommend you to take a look into [cipher suites](https://en.wikipedia.org/wiki/Cipher_suite).

- The implementation of [Rate Limiting](https://en.wikipedia.org/wiki/Rate_limiting) must be present on this project

- You should encrypt at least the clients passwords. As a Bonus you can also encrypt the database, for this you will have to create a password for your database.

[Sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#session-management-waf-protections) and [cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies) were implemented in the [previous project](../README.md) but not under-pressure (tested in an attack environment). So this time you must take this into account.

- Clients session cookies should be unique. For instance, the session state is stored on the server and the session should present an unique identifier. This way the client has no direct access to it. Therefore, there is no way for attackers to read or tamper with session state.

### Hints

- You can take a look at the `openssl` manual.
- For the session cookies you can take a look at the [Universal Unique Identifier (UUID)](https://en.wikipedia.org/wiki/Universally_unique_identifier)

### Instructions

- You must handle website errors, HTTPS status.
- You must handle all sort of technical errors.
- The code must respect the [**good practices**](../../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- All [standard Go](https://golang.org/pkg/) packages are allowed.
- [autocert](https://pkg.go.dev/golang.org/x/crypto/acme/autocert)
- [sqlite3](https://github.com/mattn/go-sqlite3)
- [bcrypt](https://pkg.go.dev/golang.org/x/crypto/bcrypt)
- [gofrs/uuid](https://github.com/gofrs/uuid) or [google/uuid](https://github.com/google/uuid)

This project will help you learn about :

- HTTPS
- [Cipher suites](https://en.wikipedia.org/wiki/Cipher_suite)
- Goroutines
- Channels
- Rate Limiting
- Encryption
  - password
  - session/cookies
  - Universal Unique Identifier (UUID)

---

## Reconstruction learning guide

> Editorial supplement only: the original 01edu instructions above and the [unaltered peer audit](./audit/README.md) remain authoritative. This guide records prerequisites, engineering implications and independent verification, not a reference implementation.

### Skills, Tech Stack & Concepts

- **Estimated level:** Advanced application hardening (editorial).
- **Tech stack:** Go and source-allowed packages, SQLite, HTML/CSS, HTTP, Git and tools explicitly required by this source extension.
- **Prerequisites:** Working Forum sessions, authentication, database storage, HTTP server configuration and HTTPS fundamentals.
- **Core concepts:** TLS and certificates, HTTP read/write/idle timeouts, rate limiting, password hashing, unique session identifiers, secure cookie attributes, configuration and secret handling.

### Suggested implementation milestones

Configure a TLS-capable deployment and certificate paths without hard-coded secrets; use secure password hashing and verification; set deliberate timeouts and request limits; restrict abusive traffic; validate session cookies and storage controls.

### Independent tests and audit cases

HTTPS access; TLS configuration; read/write/idle timeouts; rate limits; password hashes rather than plaintext stored in SQLite; unique session identifiers; certificate configuration externalized; expired/logout sessions rejected; only source-permitted packages.

### Requirement and security interpretation

The source audit calls for password 'encryption', but one-way salted password hashing is the proper credential-storage design. Distinguish this secure implementation recommendation from the original wording. The requirements for HTTPS, rate limiting and session IDs belong to this extension and do not retroactively change the text of the base project.

### Learning Resources

- [Go TLS Config](https://pkg.go.dev/crypto/tls#Config)
- [Go HTTP Server](https://pkg.go.dev/net/http#Server)
- [Go bcrypt](https://pkg.go.dev/golang.org/x/crypto/bcrypt)
- [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [OWASP TLS](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- [Original good-practices requirements](../../good-practices/README.md)
