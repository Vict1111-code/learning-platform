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


## Final three subjects and structural checks — 2026-11-05

- **Smart Road:** appended project-specific prerequisites, fixed-step simulation and reservation/route logic, three speed states, positive spacing, simultaneous-arrival collision tests, arrow/R/Esc controls and audited post-exit statistics. The original Rust Piscine `road_intersection` is the subject-named predecessor; its **precise recreated Piscine quest placement has not yet been identified** in the current Rust `QUESTS.md`, so the subject's official source link is retained rather than asserting a missing local exercise.
- **Ray Tracing (`rt`):** appended 3-D ray/object geometry, shadows, camera control, valid `P3` generation, resolution checks, four mandatory **800×600** output scenarios, documentation and bonus separation. `rt/raytrace.png` is already pinned by the source manifest. A historical PPM example appears malformed; the Netpbm plain PPM reference clarifies that the actual program should emit valid P3 data rather than copying the example verbatim.
- **Multiplayer FPS:** appended UDP client/server architecture and protocol, multi-client synchronization, maze/minimap/camera functionality, 10-client threshold, three harder levels, greater-than-50-FPS condition and three-minute test run, plus editorial packet-loss tests. No TCP-only substitution is permissible.
- **Coverage:** All **8 of 8** source-confirmed Architecture READMEs now have individualized guidance. The eight canonical audit files and one source ray-tracing image remain under the original-source SHA gate.
- **Structural CI:** new `scripts/validate_architecture_structure.py` enforces the eight-subject roster, one separate editorial guide per subject, prerequisite/skills/milestones/resources headings, manifest and original audit presence, local editorial links, index/quest navigation and source asset presence. Preserved historical links are warned about separately. `.github/workflows/validate-curriculum.yml` now invokes it after the Architecture source-integrity checker.
- **Local links checked by direct GitHub file retrieval:** `../../00-Piscines/piscine-rust/QUESTS.md`, `../../01-Imperative-Go/ascii-art-web/dockerize/README.md` and both legacy extension `audit.md` files exist on the feature branch. The original Filler relative link `../ascii-art-web/dockerize/README.md` is still broken in this track and intentionally preserved, with the working cross-track route documented editorially.
- **Legacy audit comparison:** `0-shell/scripting/audit.md` is byte-for-byte identical to `audit/README.md`; `0-shell/job-control/audit.md` **differs** from its canonical `audit/README.md` (the first command is an `ls -lRr /` background job in legacy versus `tar -czf home.tar.gz .` in canonical). Treat the canonical audit in the source manifest as authoritative for this reconstruction; preserve and investigate the legacy variant.
- **External resource sampling:** The Netpbm PPM format documentation, Rust standard `UdpSocket` documentation and Ray Tracing in One Weekend were discoverable from public web search on this date. This is **not** a per-URL availability audit; SDL2 API, historic sprite providers, YouTube examples, third-party licenses and remaining original links still need direct HTTP-level checking.
- **Prerequisite review:** `road_intersection` → Smart Road is explicit in the source; Rust vector/geometry → `rt` is conceptually necessary; socket and game-loop skills → Multiplayer FPS are conceptually necessary. `localhost` (HTTP/TCP) is **recommended**, not a proven strict prerequisite for UDP FPS. The six-quest order remains **editorial**; Galaxy official placement and the older target count of 20 remain unresolved.

### Verification boundary

New script and CI wiring were committed. A passing **post-commit** GitHub Actions run must be inspected independently before claiming a green structural gate. No game, renderer, simulator, HTTP server, UDP service or original Filler Docker engine was executed during this editorial batch.

### Remaining Architecture acceptance work

1. Inspect the latest CI result and remedy any structural checker failures, without mutating preserved source statements.
2. Verify every external resource URL with dated HTTP status, redirect final target and any license/access caveats; historical source URLs should remain verbatim when stale.
3. Locate `road_intersection` in the source-backed Piscine/Galaxy catalog and decide whether it needs a local alias/reference or a verified placement.
4. Resolve the historic Job Control audit variance, compare prerequisites to the authoritative Galaxy graph, and reconcile the unsubstantiated planning count of 20.
5. Record any corrections and next actions in `curriculum/AGENT.md`.


## Follow-up: source-resource inventory and prerequisite evidence — 2026-11-05

### Source links: deterministic inventory plus optional live checker

- Added `scripts/audit_architecture_links.py`: walks all eight Architecture READMEs, separates historical source URLs from editorial resources, deduplicates URLs, outputs an offline inventory, and supports `--check --output <file.json>` for bounded HTTP HEAD/GET checking with response status, final redirect, method and error classification. It does not modify URLs or require credentials. The offline inventory command is wired into curriculum CI; **live third-party network checks intentionally remain opt-in**, since failures may be transient.
- Initial direct extraction from the eight READMEs identified **approximately 55 unique web references**; URL counts should be taken from the new script's executed output rather than treating this preflight extraction as a final certified count.
- Public web checks confirmed the official `road_intersection` 01edu subject page, `Ray Tracing in One Weekend`, the historical TechTarget UDP article, and the Time Fantasy free-graphics page resolved during this batch. The Time Fantasy page warns that some graphics are restricted to noncommercial use and that individual asset posts govern licensing; learners must verify licenses individually.
- The 01edu `filler.zip` asset and `mobilegamegraphics.com/.../freestuff/` page could not be retrieved using the verification browser. **This is not proof they are gone**; their HTTP status, availability, and asset equivalence remain unverified. Preserve the official URLs in original text. Additional sources (video examples, SDL2 versions, historical links) remain to be checked by the opt-in command or other HTTP client.

### Prerequisite and audit evidence

- The official `road_intersection` subject remains publicly accessible at `https://public.01-edu.org/subjects/road_intersection/`. Its requirements include traffic lights and fixed vehicle velocity, while **Smart Road specifically replaces the signal-control model and requires multiple speeds**. Treat this as source-confirmed conceptual progression, **not** equivalent acceptance criteria.
- The current reconstructed Rust Piscine `QUESTS.md` does not identify `road_intersection` by that name. Its physical Galaxy/quest placement is still unresolved, so the original external link is more accurate than inventing a local exercise location.
- `0-shell/job-control/audit.md` differs from the canonical `0-shell/job-control/audit/README.md`: the legacy example uses `ls -lRr / 2>1 >/dev/null &` while the canonical example starts with `tar -czf home.tar.gz . &`. The `scripting/audit.md` and `scripting/audit/README.md` compare exactly. Both variants stay intact, and the official manifest pins canonical audit SHA.
- The latest post-handoff commit `08aa70eb` did not return any GitHub combined statuses or workflow-run records through available GitHub connector queries. **No post-change CI success is claimed**. Current implementation changes need their own CI confirmation.

### Still open

Execute the optional live URL audit in a network-capable checkout, inspect GitHub Actions directly, investigate canonical/legacy Job Control audit semantics, resolve `road_intersection` catalog placement, and reconcile the historical target count **20** with a named authoritative Galaxy listing. README guides are educational deliverables, not runnable Rust project solutions.

## Official dual-audit provenance and source asset listing — 2026-11-05

- **Resolved source provenance:** Both `01-edu/public@master/subjects/0-shell/job-control/audit.md` and `.../audit/README.md` exist upstream as distinct files, not reconstruction artifacts. Their official Git blob SHAs are `781b3766e9b800e5dc8ea70cf32f2d0d5a5846ac` (legacy, initial `ls` background job) and `cef148bb71b7ef85ce0ded6973cf8cf1aec0f369` (canonical directory audit, initial `tar` background job); each local file has an **exact matching Git blob SHA**. Preserve both: an upstream conflict is not a license to delete or merge either audit.
- **Scripting duplicates:** `subjects/0-shell/scripting/audit.md` and `subjects/0-shell/scripting/audit/README.md` are both official and have the same SHA `dfcc4f26daf90c26d744e073eb60a3ebec77ebc9`; local copies match.
- **Stronger manifest gate:** `SOURCE-MANIFEST.json` now includes `legacy_audits` with both original SHA-verified legacy files. `scripts/validate_architecture_sources.py` independently checks their presence and blob integrity in addition to the eight original statements, eight canonical audits and the raytracing image.
- **Structural preflight:** Direct GitHub reads confirmed each of the **8/8** current READMEs contains exactly one original/editorial separator and all four mandatory guide headings. This is a remote-file structure inspection, **not** a completed local execution of the Python validators or confirmation of Actions success.
- **Filler asset:** Official https://assets.01-edu.org/filler/ index explicitly lists `filler.zip` (10 MiB; directory listing timestamp 2023-10-04). This verifies an official hosted file **listing**, but download of https://assets.01-edu.org/filler/filler.zip was inaccessible to the browser; bytes, checksum and bundled Docker engine were **not** validated.
- **Legacy external link:** The old TechTarget UDP link redirects to `https://www.techtarget.com/news/What-is-User-Datagram-Protocol-UDP/858069/`. Preserve the historical URL inside source text; prefer stable Rust stdlib/RFC 768 primary resources for the editorial supplement.
- **GitHub CI status limitation:** The connector reports no commit combined statuses and no PR-associated workflow runs for the previously recorded latest commits. That does not demonstrate that Actions passed or failed. Run the complete scripts in a checkout and inspect the actual Actions page before certifying.


## Architecture validator regressions and source-aware prerequisites — 2026-11-05

- **New test suite:** `scripts/test_architecture_validators.py` creates a synthetic eight-subject curriculum in a temporary directory and verifies: clean structure, broken editorial link failure, preserved broken historical link as warning, missing source asset failure, missing required section failure, fenced-code link exclusion, duplicate guide-boundary failure, URL-inventory deduplication and parenthesized URL normalization. Tests use synthetic files; no real project solution or paid service is needed.
- **CI wiring:** `.github/workflows/validate-curriculum.yml` now runs `python3 -m unittest scripts.test_architecture_validators -v` following the Architecture structural gate. This validates the *validator's expected behavior* separately from checking actual lesson files. The test suite and CI wiring are committed; no passing workflow run was available through the GitHub status connector at the time of writing.
- **Dependency audit:** Added [PREREQUISITES.md](./PREREQUISITES.md) classifying every source-confirmed Architecture subject as source-explicit, technical or recommended. Separates sibling 0-Shell extensions, the Rust Piscine `road_intersection` predecessor, optional Docker instruction for Filler, geometry for `rt`, and UDP game skills versus optional `localhost` practice.
- **Navigation checks:** [INDEX.md](./INDEX.md) and [QUESTS.md](./QUESTS.md) now reference the prerequisite evidence document. The Architecture structural validator requires this document and verifies its local links.
- **Still unverified:** The current Rust Piscine quest index lacks a named local `road_intersection` entry; official Galaxy placement and the planning count 20 are not proven. External link inventory exists, but exhaustive live HTTP verification and the contents of the Filler engine ZIP are not certified. Latest full GitHub Actions success and all regression test results must be checked independently before final track sign-off.

## Regression verification and CI trigger hardening — 2026-11-05

- Added `scripts/test_architecture_sources.py`, an eight-case synthetic regression suite for source-hash integrity: unchanged originals, allowed editorial append, tampered original instruction, tampered canonical/legacy audit, missing canonical/legacy audit, and altered raytrace asset.
- Executed **isolated local reproductions** of both Architecture regression suites against synthetic fixtures: `scripts.test_architecture_sources` **8/8 passed**, `scripts.test_architecture_validators` **9/9 passed**, total **17/17**. This was a reconstituted local reproduction of the script logic, **not an authenticated checkout of the private repository** and not an actual GitHub Actions result. The repository test files and workflow wiring are committed independently.
- GitHub Actions workflow now runs both suites and the real-tree source/structure/link-inventory gates. Changed pull-request path filters from only `scripts/validate_curriculum.py` to `scripts/**` and `tools/**` so future tests or validator changes trigger CI.
- Fetched all eight existing Architecture READMEs again from the feature branch and independently inventoried web references. **55 unique external URLs**, **26** appearing in original source sections, **30** in editorial sections, with **1 shared between both** (25 source-only, 29 editorial-only). This is a **static URL inventory** and does not imply 55 live HTTP successes. Use `scripts/audit_architecture_links.py --check --output architecture-links.json` in a network-enabled checkout for per-link reachability/redirect evidence.
- Original task content, canonical audits, legacy audits, and required assets were **not modified**. Eight Architecture subject guides remain enriched.
- Outstanding final gates: CI success for the current feature commit; complete live external URL audit; verify download/checksum/content of Filler official ZIP; locate Galaxy placement of `road_intersection`; independently reconcile the previously claimed Architecture count of 20 with a named source.

