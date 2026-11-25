## forum-moderation

### Objectives

You must follow the same [principles](../README.md) as the first subject.

The `forum moderation` will be based on a moderation system. It must present a moderator that, depending on the access level of a user or the forum set-up, approves posted messages before they become publicly visible.

- The filtering can be done depending on the categories of the post being sorted by irrelevant, obscene, illegal or insulting.

For this optional you should take into account all types of users that can exist in a forum and their levels.

You should implement at least 4 types of users :

#### Guests

- These are unregistered-users that can neither post, comment, like or dislike a post. They only have the permission to **see** those posts, comments, likes or dislikes.

#### Users

- These are the users that will be able to create, comment, like or dislike posts.

#### Moderators

- Moderators, as explained above, are users that have a granted access to special functions :
  - They should be able to monitor the content in the forum by deleting or reporting post to the admin
- To create a moderator the user should request an admin for that role

#### Administrators

- Users that manage the technical details required for running the forum. This user must be able to :
  - Promote or demote a normal user to, or from a moderator user.
  - Receive reports from moderators. If the admin receives a report from a moderator, he can respond to that report
  - Delete posts and comments
  - Manage the categories, by being able to create and delete them.

### Instructions

- You must handle website errors, HTTPS status.
- You must handle all sort of technical errors.
- The code must respect the [**good practices**](../../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- All [standard go](https://golang.org/pkg/) packages are allowed.
- [sqlite3](https://github.com/mattn/go-sqlite3)
- [bcrypt](https://pkg.go.dev/golang.org/x/crypto/bcrypt)
- [gofrs/uuid](https://github.com/gofrs/uuid) or [google/uuid](https://github.com/google/uuid)

This project will help you learn about:

- Moderation System
- User access levels

---

## Reconstruction learning guide

> Editorial supplement only: the original 01edu instructions above and the [unaltered peer audit](./audit/README.md) remain authoritative. This guide records prerequisites, engineering implications and independent verification, not a reference implementation.

### Skills, Tech Stack & Concepts

- **Estimated level:** Intermediate authorization and governance (editorial).
- **Tech stack:** Go and source-allowed packages, SQLite, HTML/CSS, HTTP, Git and tools explicitly required by this source extension.
- **Prerequisites:** Forum users/posts/comments, persisted sessions, authenticated permissions and basic database transactions.
- **Core concepts:** Guest, user, moderator and administrator roles, privileged actions, moderator application/approval and demotion, content classification, reporting and auditable workflow.

### Suggested implementation milestones

Represent the four source-required roles in the data model; enforce permissions on the server; implement moderator request and administrator approval; allow permitted moderation/report actions and promotion/demotion.

### Independent tests and audit cases

Guests can only view; users can post, comment and react; admin receives moderator requests; approval grants moderator rights; moderator deletion/report reaches admin; admin can respond and revoke privileges; unauthorized direct HTTP requests fail.

### Requirement and security interpretation

The distinction between hiding/removing content and reporting illegal/obscene content is audit-specific. Record enough state to demonstrate admin review rather than equating 'reported' with 'deleted'.

### Learning Resources

- [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [OWASP Access Control](https://owasp.org/www-community/Access_Control)
- [Go net/http](https://pkg.go.dev/net/http)
- [SQLite transactions](https://www.sqlite.org/lang_transaction.html)
- [Original good-practices requirements](../../good-practices/README.md)
