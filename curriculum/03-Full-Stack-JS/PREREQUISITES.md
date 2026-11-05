# Full Stack (JavaScript) — Source-aware prerequisite matrix

> **Evidence status:** 2026-11-05. The **11 source-confirmed subject directories** are mapped by source-explicit extensions, cross-track requirements and recommended technical preparation. This is an **editorial dependency graph**, not an authenticated 01edu Galaxy unlock graph. Do not move subjects or infer 18 missing tasks from the historical planning count of 29.

## Interpretation

**Source-explicit:** The preserved original statement directly names an earlier project/extension or says to use its implementation. **Source-described prior experience:** The source references something previously done without necessarily imposing a hard unlock. **Technical/recommended:** Skills help with the task but are not mandatory completion of another named project. **Optional extension:** A separately audited enhancement of a mandatory base project; its peers are not mutually dependent.

| Subject | Preparation or required predecessor | Evidence and placement |
| --- | --- | --- |
| [GraphQL](./graphql/README.md) | JS Piscine, asynchronous HTTP requests, JWT/Bearer authorization, SVG; authorized platform account | Technical foundation; **standalone** project. The source `((DOMAIN))` placeholder is campus-specific |
| [Make Your Game](./make-your-game/README.md) | JS Piscine DOM/events/CSS, game-state modeling, browser performance tools | Technical; independent browser-game foundation |
| [Different Maps](./make-your-game/different-maps/README.md) | [Make Your Game](./make-your-game/README.md); grid indexing, tilesets, CSS sprites | **Source-explicit optional extension**; distinct from other game extensions |
| [History](./make-your-game/history/README.md) | [Make Your Game](./make-your-game/README.md); event/state transitions | **Source-explicit optional extension**; does not require Different Maps |
| [Score Handling](./make-your-game/score-handling/README.md) | [Make Your Game](./make-your-game/README.md); Go `net/http` and JSON | **Source-explicit optional extension**; **Go standard-library-only backend** mandatory inside this extension |
| [Real-Time Forum](./real-time-forum/README.md) | [Go Forum](../01-Imperative-Go/forum/README.md), Go, SQLite, sessions, vanilla JS, WebSockets | Source references the previous Forum and its SQLite concepts; **source-described prior experience**. Its original relative link broke after relocation |
| [Typing in Progress](./real-time-forum/typing-in-progress/README.md) | [Real-Time Forum](./real-time-forum/README.md) chat and WebSockets | **Source-explicit optional extension**; two-user typing indicator, no stored typing record required |
| [Social Network](./social-network/README.md) | Go + SQLite + migrations + Docker; JS frontend framework; HTTP sessions and WebSockets | Technical; Real-Time Forum is **useful preparation**, not a formally mandated predecessor. **Unlike Real-Time Forum, a JS framework is required** |
| [Cross-Platform AppImage](./social-network/cross-platform-appimage/README.md) | [Social Network](./social-network/README.md) backend and website; Electron and desktop packaging | **Source-explicit optional extension**. Must interoperate with mandatory Social Network; source calls for Windows, Linux and macOS |
| [Mini Framework](./mini-framework/README.md) | JS DOM/routes/state/events; [Social Network](./social-network/README.md) provides prior framework usage | Source describes **having used a framework** in Social Network; building a framework from scratch is mandatory here; **no external high-level frontend framework** |
| [Bomberman DOM](./bomberman-dom/README.md) | **[Mini Framework](./mini-framework/README.md)**, [Make Your Game](./make-your-game/README.md), WebSockets | **Source-explicit dependency** on learner-built Mini Framework and game-performance principles. [Different Maps](./make-your-game/different-maps/README.md) is a **source-suggested optional aid**, not a gate |

## Dependency graph (conceptual, not Galaxy unlock metadata)

```text
JavaScript Piscine ────┬──> GraphQL
                      ├──> Make Your Game ──┬──> Different Maps (optional)
                      │                     ├──> History (optional)
                      │                     └──> Score Handling (optional, Go API)
                      └──> UI/DOM foundations

Go Forum / Go skills ────> Real-Time Forum ───> Typing in Progress (optional)
Go + SQLite + Docker + JS framework ────────> Social Network ───> Electron extension (optional)
Social Network (framework usage experience) ─> Mini Framework (build your own)
Mini Framework + Make Your Game principles ──> Bomberman DOM (multiplayer capstone)
```

The diagram denotes conceptual preparation, not that completing all sibling projects is required. GraphQL has no original dependency on Make Your Game, Real-Time Forum or Social Network.

## Original contract differences to preserve

- **Frameworks:** Make Your Game and Real-Time Forum prohibit frontend frameworks, **Social Network requires one**, Mini Framework must be built without an existing framework, and Bomberman DOM must use **that learner-built Mini Framework only**.
- **Backend languages:** Real-Time Forum, Social Network and Score Handling use **Go** even though this track is called Full Stack (JS). The Score Handling statement permits only Go standard-library packages, whereas its audit mentions Gorilla; prefer the stricter statement pending assessor clarification.
- **Multiplayer timing:** Bomberman DOM statement's “more than 2” lobby wording differs from its audit's two-player start after 20 seconds; retain both texts and test against the explicit original audit case.
- **Historical cross-track links:** Go Forum and Good Practices were moved into `../01-Imperative-Go/`; never rewrite the preserved official statement or audit link texts. Editorial links target the reconstructed locations.

## Remaining Galaxy and acceptance questions

1. Find an official, named Galaxy node list that explains the earlier planning count **29**; currently **11** local original subject specifications are source-confirmed. A planning count alone must not create placeholder exercises.
2. Determine whether Galaxy actually enforces the six editorial quest groups or uses alternate unlock ordering. The source itself supports the extension prerequisites and Bomberman dependency, not every topological tie.
3. Confirm complete GitHub Actions execution, source-hash/structure/regression results, and externally linked resource reachability. The [validation log](./VALIDATION.md) tracks these separately.
