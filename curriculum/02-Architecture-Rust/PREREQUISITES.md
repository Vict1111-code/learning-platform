# Architecture (Rust) — Source-Aware Prerequisite Matrix

> **Status:** Editorial dependency assessment, 2026-11-05. Based on the preserved 01edu subject requirements and audits. It is **not** an official Galaxy unlock graph. Do not move project directories or create absent subjects from this document alone.

## Evidence levels

- **Source-explicit:** An original task names an earlier exercise or project.
- **Technical:** Knowledge demonstrably needed to carry out the task, but the source does not necessarily mandate a specific prior project.
- **Recommended:** A convenient learning sequence; do not block students who already have equivalent skills.
- **Unresolved:** Named Galaxy or reconstructed course placement not yet verified.

| Reconstructed project | Minimum foundations | Prior task relationship | Evidence | Placement |
| --- | --- | --- | --- | --- |
| [0-shell](./0-shell/README.md) | Rust ownership, filesystem APIs, parsing and Unix semantics | Rust Piscine core systems foundations | Technical | Quest 01 |
| [0-shell/scripting](./0-shell/scripting/README.md) | Basic shell interpreter, variables, parser state | [0-shell](./0-shell/README.md) | Source-explicit extension | Quest 01, after base |
| [0-shell/job-control](./0-shell/job-control/README.md) | Shell process model, signals, process groups | [0-shell](./0-shell/README.md) | Source-explicit extension | Quest 01, after base; not strictly dependent on scripting |
| [localhost](./localhost/README.md) | Rust sockets, I/O, HTTP/1.1 framing, OS events | Rust systems foundations; shell work is optional practice | Technical | Quest 02 |
| [filler](./filler/README.md) | 2-D grids, parsing, strategy and tests; Docker | [ASCII Art Web Dockerize](../01-Imperative-Go/ascii-art-web/dockerize/README.md) is named by an **original relative link that is broken in this reconstructed location** | Source-explicit resource reference, not proven formal prerequisite | Quest 03 |
| [smart-road](./smart-road/README.md) | Rust structs, event loop, 2-D motion, scheduling, collision checks | Official [road_intersection](https://public.01-edu.org/subjects/road_intersection/) Rust Piscine raid | Source-explicit conceptual predecessor; **local location unresolved** | Quest 04 |
| [rt](./rt/README.md) | Linear algebra, rays, intersections, 3-D geometry and I/O | Rust Piscine vector/mathematics experience | Technical; no specific prior Architecture task required | Quest 05 |
| [multiplayer-fps](./multiplayer-fps/README.md) | UDP sockets, rendering, real-time game loop, world state | [localhost](./localhost/README.md) is useful networking practice but its HTTP/TCP solution is **not** a prerequisite | Recommended, not source-mandated | Quest 06 |

## Confirmed contract boundaries

1. **Base shell versus extensions:** 0-shell prohibits implementation through external command binaries; Job Control's examples use background external commands and redirection. The source contract for each extension must be evaluated separately. Job Control and Scripting can be approached independently once the base shell exists.
2. **Road Intersection versus Smart Road:** the predecessor has traffic-light control and fixed vehicle speed, whereas Smart Road requires signal-free scheduling and at least three speed states. The prior project supplies concepts, not reusable identical audit criteria.
3. **TCP HTTP versus UDP game:** Localhost teaches one-thread HTTP/1.1 server/event-driven I/O; Multiplayer FPS mandates UDP. Shared networking fundamentals justify an editorial sequence, not a literal protocol dependency.
4. **Rendering independence:** Ray Tracing need not depend on Smart Road's simulation engine; the two independently use coordinate mathematics.

## Open placement decisions

- Identify the official Galaxy unlock/raid placement of `road_intersection`. The [current reconstructed Rust Piscine quest index](../00-Piscines/piscine-rust/QUESTS.md) does not name it, so the authoritative external subject link is used here instead of fabricating a local directory.
- Reconcile the previous Architecture planning number **20** with a named official Galaxy list. This repository currently verifies **eight subject instructions** (six parents plus two shell extensions), not 20.
- Do not impose quest-number dependencies in code until an authoritative graph or audit requires them.

## Validation and changes

The Architecture [QUESTS](./QUESTS.md) guide remains the learner-facing recommended sequence. Historical task and canonical/legacy audit bytes remain protected by `scripts/validate_architecture_sources.py`; local navigation is checked by `scripts/validate_architecture_structure.py`.
