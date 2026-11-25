# Imperative (Go) — Progressive Project Path

> **Status: First-pass source-based learning sequence; physical directories remain unchanged.** Unlike the Piscines, these projects have parent/extension relationships that must remain navigable. The order below is an **editorial recommendation**, not a claim about official Galaxy unlock order or assessment conditions.

## Scope and count reconciliation

The current `curriculum/01-Imperative-Go` tree contains **six base project directories plus 17 extension project directories = 23 subject folders**. The earlier **62** is a **planning count of uncertain origin**, not a verified list of subject names. The historical root README separately lists **61 files**, not 61 projects; counting instruction/audit files as exercises would be incorrect. No set of **39 named missing subjects** has been established. See [CATALOG-RECONCILIATION.md](./CATALOG-RECONCILIATION.md). `good-practices/` is a shared resource, not an exercise.

## Entry requirements

Complete the Go Piscine fundamentals (Go syntax and runes/strings, maps/slices, algorithms and filesystem/CLI work). Be able to use GitHub, Go modules, write functions and tests, inspect errors and explain complexity. Reuse earlier learning as a prerequisite, **not** as prewritten solutions unless the source permits it.

> **2026-11-25 update:** the official audited project `my-ls` (`01-edu/public@cf255dd8`, absent from the original snapshot) was recovered with its original statement and audit, bringing the verified total to **24 subject folders** (7 base + 17 extensions). See the [2026-11-25 recovery manifest](../RECOVERED-AUDITED-PROJECTS-2026-11-25.json).

## Progressive sequence (24 source projects)

### Quest 01 — Text processing and file transformations

Build on the Go Piscine: manipulate strings, tokens, punctuation, numeric representations, command-line arguments, files and table-driven tests.

1. [`go-reloaded`](./go-reloaded/README.md) — File-based text rewriting, parsing, transformation rules and verification
2. [`my-ls`](./my-ls/README.md) — Reimplement `ls` (`-l`, `-R`, `-a`, `-r`, `-t`): filesystem metadata, sorting and exact `ls -l` formatting

### Quest 02 — ASCII art renderer and extensions

Implement the exact original glyph/banner renderer, then extend it without breaking earlier output contracts.

1. [`ascii-art`](./ascii-art/README.md) — Base renderer, printable-character mapping and newline handling
2. [`ascii-art-fs`](./ascii-art/fs/README.md) — Banner selection and argument validation
3. [`ascii-art-output`](./ascii-art/output/README.md) — File output and CLI flags
4. [`ascii-art-color`](./ascii-art/color/README.md) — ANSI/RGB presentation and substring targeting
5. [`ascii-art-justify`](./ascii-art/justify/README.md) — Terminal-width-sensitive alignment
6. [`ascii-art-reverse`](./ascii-art/reverse/README.md) — Decode glyph output back into source text

### Quest 03 — Graph algorithms and optimization

Use maps, graphs, parsing, pathfinding and turn-based scheduling; this standalone CLI capstone can be studied before web apps.

1. [`lem-in`](./lem-in/README.md) — Ant-farm parsing, path selection, graph traversal and traffic constraints

### Quest 04 — Go HTTP services and delivery

Reuse the ASCII renderer behind HTTP endpoints and a browser interface; introduce templates, request handling and deployment concepts.

1. [`ascii-art-web`](./ascii-art-web/README.md) — GET/POST, HTML forms, templates and status codes
2. [`ascii-art-web-stylize`](./ascii-art-web/stylize/README.md) — CSS, responsive and usable form design
3. [`ascii-art-web-export-file`](./ascii-art-web/export-file/README.md) — Download/export responses and HTTP headers
4. [`ascii-art-web-dockerize`](./ascii-art-web/dockerize/README.md) — Docker image, container, Dockerfile and metadata

### Quest 05 — External API integration and visualization

Consume the source-provided artists API, structure and present its data, then add discovery and geographic interfaces.

1. [`groupie-tracker`](./groupie-tracker/README.md) — HTTP client, JSON, data relationships and pages
2. [`groupie-tracker-visualizations`](./groupie-tracker/visualizations/README.md) — Usable presentation of API-derived data
3. [`groupie-tracker-search-bar`](./groupie-tracker/search-bar/README.md) — Multi-attribute search, suggestions and case handling
4. [`groupie-tracker-filters`](./groupie-tracker/filters/README.md) — Date/size/location range and checkbox filters
5. [`groupie-tracker-geolocalization`](./groupie-tracker/geolocalization/README.md) — Geocoding, maps and markers

### Quest 06 — Persistent multi-user web systems

Build on HTTP and data modeling to deliver a forum with SQLite, authentication and extensions involving operational risks.

1. [`forum`](./forum/README.md) — SQLite data modeling, authentication, posts, comments and reactions
2. [`forum-authentication`](./forum/authentication/README.md) — Google and GitHub sign-in integration
3. [`forum-image-upload`](./forum/image-upload/README.md) — File uploads and validation
4. [`forum-moderation`](./forum/moderation/README.md) — Roles and approval workflows
5. [`forum-advanced-features`](./forum/advanced-features/README.md) — Notifications, edit/delete and activity
6. [`forum-security`](./forum/security/README.md) — Transport protection, rate limiting and secure session practices

## Project verification and assessment guidance

- For each project, read the original `README.md` and any `audit/README.md` before work. Audits are assessment references, **not replacements for the source contract**.
- Confirm exact required file names, flags, status codes, output, allowed libraries and bonus/extension distinctions. Preserve original instructions and audit content verbatim.
- Create independent tests for common cases, boundaries, malformed inputs and the original examples. Do not claim the tests are official grading tests.
- Recheck relative assets after any structural move. Shared `good-practices/README.md` is now restored from the official public source.
- The original Groupie Tracker API is a historical URL and needs a current availability/source check before self-contained learning can be certified.
- This path is currently a **navigation overlay**; no base/extension folders were moved. This approach keeps relative links and project assets stable while authoring and dependency verification proceeds.

## Next implementation stages

1. Deepen Quest 01 `go-reloaded` README with source-specific skills, prerequisites, test matrix and resources while preserving its audit and historical source.
2. Validate each of the other five base project statements against official 01edu public subjects, and review extension audit dependencies.
3. Inspect and repair local/external project links, including missing banners, example fixtures, Groupie Tracker API and source references.
4. Expand exercise-specific learning sections across all 17 extensions; progressively validate each completed quest.
5. Reconcile the 62-subject catalog against the source repos and Galaxy before creating any new project directories; finalize and automate structural checks.

## Related documentation

- [Original imperative catalog](./INDEX.md)
- [Shared good practices](./good-practices/README.md)
- [Project handoff and work log](../AGENT.md)
- [Piscine validation evidence](../00-Piscines/VALIDATION-REPORT.md)
