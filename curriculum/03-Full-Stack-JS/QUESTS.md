# Full Stack (JavaScript) — Progressive Project Path

> **Status:** First-pass, source-informed editorial sequence. Original projects, extensions and audits remain in their existing directories. This order is **not** claimed to be the official Galaxy unlock order.

## Verified directory inventory

Six parent projects and five extensions = **11 current subject directories**, all with an original README and `audit/README.md`. The earlier planning figure **29** is not a verified subject-folder count.

| Parent | Extensions | Count |
| --- | --- | ---: |
| `make-your-game` | `different-maps`, `history`, `score-handling` | 4 |
| `graphql` | — | 1 |
| `real-time-forum` | `typing-in-progress` | 2 |
| `social-network` | `cross-platform-appimage` | 2 |
| `mini-framework` | — | 1 |
| `bomberman-dom` | — | 1 |
| **Total** | **5** | **11** |

## Entry prerequisites

Complete the JavaScript Piscine foundations (DOM, browser events, forms, asynchronous requests, HTML/CSS, JavaScript modules and debugging), plus practical Go HTTP/database skills for projects whose original specifications explicitly require Go.

## Recommended quests

### Quest 01 — Browser API and data visualization

1. [`graphql`](./graphql/README.md) — authenticate to the platform, query user data with GraphQL, and visualize statistics with at least two SVG graphs. The source endpoint contains a **platform-specific `((DOMAIN))` placeholder**, not an immediately runnable public API.

### Quest 02 — DOM game fundamentals

2. [`make-your-game`](./make-your-game/README.md) — keyboard-driven, measured 60-FPS DOM game. **No Canvas or frontend framework** in the original base specification.
3. [`make-your-game/different-maps`](./make-your-game/different-maps/README.md) — optional extension: engine-generated tile maps and sprite sheets, without a tile editor.
4. [`make-your-game/history`](./make-your-game/history/README.md) — optional story-mode extension with an introduction, progress event and ending.
5. [`make-your-game/score-handling`](./make-your-game/score-handling/README.md) — optional scoreboard extension with ranking, pagination and a **Go standard-library-only** JSON HTTP API. This is **not** a JavaScript backend task.

The three extensions are siblings: they share the base game, but one does not require completion of the others.

### Quest 03 — Real-time Go/JavaScript applications

6. [`real-time-forum`](./real-time-forum/README.md) — Go/SQLite/WebSockets backend and vanilla JavaScript single-page frontend; registration, posts and private messaging.
7. [`real-time-forum/typing-in-progress`](./real-time-forum/typing-in-progress/README.md) — optional live typing presence over WebSockets. It builds on the real-time chat feature rather than requiring the game projects.

**Historical cross-track prerequisite:** Real-Time Forum points to the previous [Go Forum](../01-Imperative-Go/forum/README.md); its original `../forum/README.md` link is not correct after reconstruction. The source text stays unmodified.

### Quest 04 — Comprehensive application delivery

8. [`social-network`](./social-network/README.md) — full-stack Go/SQLite and JavaScript app: users, follows, posts, groups, chat, migrations and separate Dockerized services. Pay attention to original framework and package constraints.
9. [`social-network/cross-platform-appimage`](./social-network/cross-platform-appimage/README.md) — optional Electron messenger using the social-network service with real-time and offline behavior.

### Quest 05 — Framework engineering

10. [`mini-framework`](./mini-framework/README.md) — implement DOM abstraction, client-side routing, state and events, and build TodoMVC using the framework. The source mentions prior framework usage as context; do not invent a formal prerequisite.

### Quest 06 — Multiplayer browser capstone

11. [`bomberman-dom`](./bomberman-dom/README.md) — explicitly depends on **your own mini-framework**, draws from Make Your Game's performance requirements, and uses WebSockets for multiplayer chat. Canvas and WebGL are prohibited.

The [source-aware prerequisite matrix](./PREREQUISITES.md) separates explicit source dependencies from optional extension relationships and editorial recommendations.

## Learning and quality rules

1. Preserve original instructions, linked assets and peer audits. Add clearly separated editorial guides instead of silently rewriting constraints or examples.
2. Treat an explicit source dependency differently from recommended conceptual sequencing. Do not transform optional extensions into mandatory requirements.
3. For each project, document prerequisites, skills, milestones, objective audit cases, source/link caveats and credible resources.
4. After changes, check original content against official `01-edu/public`, validate nested local Markdown links, verify required assets and distinguish live URL failures from historical source preservation.
5. Keep [INDEX.md](./INDEX.md), [VALIDATION.md](./VALIDATION.md) and [../AGENT.md](../AGENT.md) current. No project solution has been implemented as part of curriculum reconstruction.

## Reconstruction status and acceptance checks (2026-11-05)

- [x] Inventory **11** actual subject folders, including five optional extensions, and their canonical audits.
- [x] Pin official `01-edu/public` README and audit Git blob SHAs and the original game illustration in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json).
- [x] Add individualized Reconstruction learning guides to all **11/11** READMEs without rewriting the originals.
- [x] Wire Full Stack original-source, structural and synthetic regression checks to curriculum CI; the structural gate now requires **exactly one guide** per README.
- [x] Inspect original cross-track references to Go Forum and Good Practices; the editorial links resolve in the feature branch while the historical broken links remain in original text.
- [ ] Verify a successful complete feature-branch GitHub Actions run; committing a workflow is **not** a green test result.
- [ ] Complete live external-resource checks and assess redirects, availability and usage rights of external assets.
- [ ] Complete the final exercise-by-exercise semantic/peer-audit review and verify the authoritative Galaxy placements. The old **29** planning count has not been reconciled to named subject nodes; don't assume 18 additional local projects exist.

Read the current [validation log](./VALIDATION.md) and [agent handoff](../AGENT.md) for source-specific caveats and exact commits.
