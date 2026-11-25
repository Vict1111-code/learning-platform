## forum-image-upload

### Objectives

You must follow the same [principles](../README.md) as the first subject.

In `forum image upload`, registered users have the possibility to create a post containing an image as well as text.

- When viewing the post, users and guests should see the image associated to it.

There are several extensions for images like: JPEG, SVG, PNG, GIF, etc. In this project you have to handle at least JPEG, PNG and GIF types.

The max size of the images to load should be 20 mb. If there is an attempt to load an image greater than 20mb, an error message should inform the user that the image is too big.

### Hints

- Be cautious with the size of the images.

### Instructions

- The backend must be written in **Go**.
- You must handle website errors.
- The code must respect the [good practices](../../good-practices/README.md)
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- All [standard go](https://golang.org/pkg/) packages are allowed.
- [sqlite3](https://github.com/mattn/go-sqlite3)
- [bcrypt](https://pkg.go.dev/golang.org/x/crypto/bcrypt)
- [gofrs/uuid](https://github.com/gofrs/uuid) or [google/uuid](https://github.com/google/uuid)

This project will help you learn about:

- Image manipulation
- Image types

---

## Reconstruction learning guide

> Editorial supplement only: the original 01edu instructions above and the [unaltered peer audit](./audit/README.md) remain authoritative. This guide records prerequisites, engineering implications and independent verification, not a reference implementation.

### Skills, Tech Stack & Concepts

- **Estimated level:** Intermediate upload security (editorial).
- **Tech stack:** Go and source-allowed packages, SQLite, HTML/CSS, HTTP, Git and tools explicitly required by this source extension.
- **Prerequisites:** Working Forum posts and access control, HTTP multipart forms, filesystem I/O and file-serving routes.
- **Core concepts:** Multipart uploads, JPEG/PNG/GIF validation, maximum 20 MB payloads, authorized attachment ownership, safe filenames/storage paths, serving images and post persistence.

### Suggested implementation milestones

Introduce image attachments without changing text-only posting; bound upload size before fully reading data; validate the content type; store and associate file metadata with a post; serve the image only through intended paths.

### Independent tests and audit cases

Create PNG, JPEG and GIF posts; reject oversize uploads with a visible message; revisit posts to verify image persistence; reject malformed content and unsafe filenames; check logged-out users cannot upload.

### Requirement and security interpretation

The 20 MB size and JPEG, PNG, GIF formats are required by the official extension, not merely suggestions. Detection by filename extension alone is insufficient as a security practice.

### Learning Resources

- [Go ParseMultipartForm](https://pkg.go.dev/net/http#Request.ParseMultipartForm)
- [Go http.MaxBytesReader](https://pkg.go.dev/net/http#MaxBytesReader)
- [Go DetectContentType](https://pkg.go.dev/net/http#DetectContentType)
- [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [Original good-practices requirements](../../good-practices/README.md)
