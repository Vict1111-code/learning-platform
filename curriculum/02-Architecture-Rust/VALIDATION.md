# Architecture (Rust) — Incremental validation report

**Date:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Scope:** Eight currently identified subjects. An enriched README is a study guide, not a completed Rust implementation.

## Verified source inventory

- **Six parent projects:** `0-shell`, `localhost`, `filler`, `smart-road`, `rt`, `multiplayer-fps`.
- **Two extensions:** `0-shell/scripting`, `0-shell/job-control`.
- **Eight original instruction files and eight original canonical peer audits** were independently fetched and compared with the corresponding `01-edu/public@master/subjects/<path>/README.md` and `audit/README.md`: **16/16 exact string matches before editorial changes**.
- Original ray-tracing image `rt/raytrace.png` matches the official Git blob SHA `891bdfe56a2586a7156ffd80f415d5de75a22b71`.
- Historical root README lists **6 Architecture projects and 19 files**; the earlier planning figure **20** is not yet supported by a named list of 20 individual subjects. Do not infer twelve actual missing project names.

## Progressive quest structure

Created [QUESTS.md](./QUESTS.md), grouping the eight projects into six editorial quests: shell foundation and extensions, low-level HTTP, grid algorithms, traffic simulation, ray tracing and UDP multiplayer architecture. Original project directories were **not** moved.

**Source contract caveat:** Original `0-shell` prohibits external-binary execution and excludes pipelines/redirection from the base requirements, whereas the original job-control extension examples include background external commands and redirection. This discrepancy is explicitly labeled in the quest guide and extension guidance; it must not be concealed by changing the original text or audit.

## First editorial enrichment batch

| README | Original task and audit | Enriched guidance |
| --- | --- | --- |
| `0-shell` | Exact original text | File operations, Rust ownership/errors, command dispatcher, forbidden external-binary shortcut, CLI test cases |
| `0-shell/scripting` | Exact original text | Script syntax, control flow, variables, source-required `create-dir` example and audit scenarios |
| `0-shell/job-control` | Exact original text | Process groups, jobs, signals, suspension, foreground/background lifecycle, audit-specific command behavior |

The three guides were appended *after* the unaltered historical statements; the original peer audits were not changed. **5/8** subject READMEs currently enriched (three 0-Shell subjects plus Localhost and Filler); **3** base projects remain.

## Automated original-source integrity gate

- [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) records official Git blob SHAs for eight project statements, eight canonical audits and one ray-tracing image, pinned to the `01-edu/public@master` tree `cf255dd85e85da3dfd55aee4873c89b25c14b04c`.
- `scripts/validate_architecture_sources.py` checks official README bytes before the clearly separated editorial guidance and checks canonical audit and asset bytes without network access.
- The script was added to `.github/workflows/validate-curriculum.yml`; [GitHub Actions run 41965484737](https://github.com/Vict1111-code/learning-platform/actions/runs/41965484737) **passed** with the gate enabled.

## Localhost and Filler enrichment — 2026-11-05

- Retrieved both local project statements and canonical audit READMEs and compared them directly with `01-edu/public@master/subjects/localhost/` and `subjects/filler/`: **4/4 exact matches** before appending editorial guidance. The source-preservation validator remains enabled in CI.
- **Localhost:** New prerequisites, concepts, milestones and independent checks cover the one-thread/one-process event loop, nonblocking epoll/equivalent dispatch, partial reads/writes, HTTP/1.1 parsing, chunked request handling, multiple host/port configuration, request body limits, GET/POST/DELETE, CGI, cookies, error codes, leaks and the original 99.5% controlled-load availability expectation. It explicitly retains the original prohibition on `tokio`, `nix` and prebuilt Rust server frameworks.
- **Filler:** New guide covers engine stdin/stdout protocol, 2D board/piece parsing, exactly one own-cell overlap, zero opponent-cell overlap, grid bounds, deterministic `X Y\\n` output, required unit tests and audit bot-match targets. Visualizer and defeating `terminator` remain bonus goals.
- **Source dependency issue:** Original `filler/README.md` references `../ascii-art-web/dockerize/README.md`, which **does not resolve in the Architecture tree**. The correct reconstructed cross-track Docker lesson exists at `../../01-Imperative-Go/ascii-art-web/dockerize/README.md` and is linked in the appended guide. The historical original was not rewritten, so an Architecture-specific link checker must explicitly account for preserved historical links.
- **External source validation:** Official RFC 9112 and Rust TcpListener docs were accessible. The source-provided `https://assets.01-edu.org/filler/filler.zip` could not be fetched by the web checker; its continued availability or complete contents are **unverified**. The Docker game engine has not been run.
- **Progress:** **5/8** Architecture subject READMEs enriched; **3 remain** (`smart-road`, `rt`, `multiplayer-fps`). No learner implementation was built.

## Not yet certified

- [x] Enrich `localhost` and `filler` with original-source/audit-specific guides.
- [ ] Enrich `smart-road`, `rt`, `multiplayer-fps` with project-specific concepts, milestones, test cases and learning resources.
- [ ] Add Architecture-specific **structural** coverage (the current new checker covers original/source hashes, not every relative link or required learning section).
- [ ] Inventory and individually verify modern external links; retain historical source URLs verbatim.
- [ ] Check the historical `0-shell/job-control/audit.md` and `0-shell/scripting/audit.md` legacy variants for differences from the canonical audits.
- [ ] Fully review dependency/placement semantics and source asset requirements for all projects; determine whether a named official Galaxy listing supports the older planning count of 20.
- [ ] No Rust shell, HTTP server, raytracer, traffic simulator, or game program was built or run for this reconstruction.

## Next batch

Audit and enrich `smart-road`, `rt`, and `multiplayer-fps` individually, then add Architecture structural/link quality gates. Preserve original Filler cross-track source link and document its editorial working equivalent. Preserve original source/audits and keep `../AGENT.md` updated after every implementation batch.
