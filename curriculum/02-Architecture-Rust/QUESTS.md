# Architecture (Rust) — Progressive Project Path

> **Status:** First-pass source-based ordering. The original project and audit directories are preserved. This is an **editorial prerequisite sequence**, not a verified official Galaxy unlock order.

## Verified track scope

The current `curriculum/02-Architecture-Rust/` directory contains **six parent subjects and two nested extensions = eight project instructions**, each with its own original peer audit:

| Parent subject | Extensions | Subject count |
| --- | --- | ---: |
| `0-shell` | `job-control`, `scripting` | 3 |
| `localhost` | None | 1 |
| `filler` | None | 1 |
| `smart-road` | None | 1 |
| `rt` | None | 1 |
| `multiplayer-fps` | None | 1 |
| **Total** | **2 extensions** | **8** |

The earlier **20** planning number has not been tied to 20 named Architecture subjects. The historical root README counts **six parent projects** and **19 files**, which is a file count rather than 19 projects. Do not invent 12 subjects.

## Entry prerequisites

Complete the Rust Piscine foundations before attempting this track: ownership, borrowing, enums and pattern matching, error handling, collections, modules/crates and Cargo tests. For systems tasks, understand Linux processes, filesystems and standard I/O; for simulations and rendering, review vectors, matrices, coordinate systems and algorithmic complexity.

## Recommended progression

### Quest 01 — Rust Unix tooling and shell internals

1. [`0-shell`](./0-shell/README.md) — implement core shell commands *from scratch* in Rust using filesystem and process/system abstractions. Do not invoke external command binaries as substitutes.
2. [`0-shell/scripting`](./0-shell/scripting/README.md) — extend the interpreter with script execution, loops/functions and the source-required `create-dir` script.
3. [`0-shell/job-control`](./0-shell/job-control/README.md) — add process/job tracking, background execution, `jobs`, `bg`, `fg`, `kill` and suspend handling.

**Contract boundary:** The optional extensions' original usage examples assume functionality (such as external commands, background jobs and redirection) beyond the base shell's deliberately restricted no-external-binaries, no-piping/redirection specification. Do not pretend both contracts are identical. Document which changes are necessary for each *extension* while preserving the base source and its own audit criteria.

### Quest 02 — Networking and protocol implementation

4. [`localhost`](./localhost/README.md) — implement a low-level Rust HTTP server using source-permitted system calls, event I/O, request parsing and static content, without forbidden server frameworks.

### Quest 03 — Algorithmic grid games

5. [`filler`](./filler/README.md) — grid representation, legal move checking, input/output protocol, opponent blocking and search/heuristics.

### Quest 04 — Simulation architecture

6. [`smart-road`](./smart-road/README.md) — build on Rust Piscine traffic-intersection concepts, add collision-free reservation/priority logic, vehicle state and visualization.

### Quest 05 — Geometry and graphics systems

7. [`rt`](./rt/README.md) — ray/object intersections, scene geometry, light/shadow calculations, camera projections and rendering. Requires earlier Rust mathematics/vector skills.

### Quest 06 — Real-time networking capstone

8. [`multiplayer-fps`](./multiplayer-fps/README.md) — real-time client/server game, UDP messaging, synchronization, player sessions and rendering. Depends conceptually on previous networking and simulation work, not necessarily on their exact code.

For the evidence level of each prerequisite, use the [source-aware prerequisite matrix](./PREREQUISITES.md). The six-quest order is recommended and not a source-proven Galaxy unlock sequence.

## Learning and assessment protocol

1. Read the unmodified official subject README and `audit/README.md` first. Preserve crate restrictions, examples, flags, input/output formats, testing conditions and bonus boundaries.
2. Use the appended **Reconstruction learning guide** for prerequisites, milestones and independent test strategy; its placement recommendations are not original grading criteria.
3. Build independent tests of malformed input, edge behavior, errors and the original peer-audit scenarios. A task specification is **not** a working implementation.
4. Verify original assets (e.g. `rt/raytrace.png`), local links, legacy external resources and dependencies separately.
5. Before a physical directory move, update all relative links, original asset paths, indexes and automated CI checks in one consistent migration.

## Quality gates still needed

- [x] Verify all eight original README/audit pairs and record exact source blob hashes.
- [x] Enrich all eight subject READMEs with individualized skills, milestones and resources.
- [ ] Continue checking shared dependencies; the original ray-tracing image is source-verified, but the Rust Piscine road-intersection placement remains unresolved.
- [x] Add Architecture structural and source-provenance validators to CI; inspect the latest run before claiming success.
- [ ] Reconcile the earlier **20** planning count against a named Galaxy source rather than inferring twelve missing exercises.
- Update [`../AGENT.md`](../AGENT.md) after **every** implementation batch.
