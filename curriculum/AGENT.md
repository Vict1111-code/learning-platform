# Curriculum Reconstruction — Agent Handoff & Working Protocol

> **Read this file first when resuming curriculum work, including in a new chat or with another coding agent.** This is a maintained project-status document, not an exercise specification.
>
> **Last substantive update:** 2026-11-05 (Africa/Lagos).
> **Repository:** [Vict1111-code/learning-platform](https://github.com/Vict1111-code/learning-platform)
> **Working branch:** `feat/piscine-progressive-quests`
> **Protected baseline:** `master` — do **not** merge, move or overwrite without explicit user instruction.
> **Most recent verified pre-handoff CI:** [run 41955790596](https://github.com/Vict1111-code/learning-platform/actions/runs/41955790596), successful on commit `b1adb51369def51aa0f76e0bbe47ef228a0bf391`. Subsequent commits must be checked independently.

## 1. Mission and user expectations

Reconstruct the public 01edu curriculum into a practical, progressively ordered, self-directed learning repository. Preserve original exercise instructions, actual contracts and audits, while enriching them with correct prerequisites, learning outcomes, technology concepts, test/edge-case guidance and primary learning resources.

**The user expects actual GitHub implementation and commits when saying “Next”, not proposals alone.** Each completed implementation must also update this `curriculum/AGENT.md` to capture exactly what changed and what remains. This protocol is intended to let another agent resume even if the current conversation is lost.

Follow the Galaxy learning progression and catalog research already captured in this project; do not confuse arbitrary folder order with the authoritative dependency order. The core foundations are Imperative (Go), Architecture (Rust) and Full Stack (JavaScript), followed by branches and specializations. Piscines are the present active phase.

## 2. Scope and progress snapshot

### Eight Piscines — present workstream

| Piscine | Current indexed exercises | Quests | Status |
| --- | ---: | ---: | --- |
| Go | 118 | 8 | All exercise READMEs accessible and enriched; Quest 01 GitHub adaptations; full semantic/prerequisite review not certified |
| JavaScript | 98 | 8 | Structured/indexed; detailed exercise-by-exercise audit remains |
| Rust | 89 | 5 | Structured/indexed; missing original `lalgebra_scalar` prerequisite restored (original baseline was 88) |
| AI | 21 | 5 | Structured/indexed; recovered assets and provenance documented; substitution and runtime equivalence remain |
| Flutter | 22 | 4 | Structured/indexed; synthetic `movie-list/movies.json` is a demo fixture, not official data |
| Blockchain | 44 | 6 | Structured/indexed; content-quality and links still need verification |
| UI | 5 | 3 | Structured/indexed; exercises can contain multiple subtasks |
| UX | 7 | 4 | Structured/indexed; exercises can contain multiple subtasks |
| **Total** | **404** | **43** | Structural CI passed; semantic certification outstanding |

**Count caveat:** 403 original exercise folders were reorganized. The previously omitted official Rust `lalgebra_scalar` task was then restored, bringing the current working tree to **404**. Do not revert to the older count of 403 in new reports.

### Go Piscine in more detail

- `curriculum/00-Piscines/piscine-go/QUESTS.md` has the explicit 8-quest, 118-exercise order. All 118 individual exercise README paths were fetched and checked for an original instruction heading and sections `Skills, Tech Stack & Concepts` and `Learning Resources`; section presence does **not** guarantee full semantic correctness.
- Quest 01: `introduction` adapted from Gitea to GitHub, with the historical original retained. Public Superhero API versions of `to-git-or-not-to-git`, `who-are-you` and `cl-camp4` are documented, with original instructions preserved. Other shell/Unix tasks received source-specific guidance. `now-get-to-work` still needs thorough source-repository/data-path verification.
- Quest 02: pointers, conversion and math READMEs enriched; `printcomb`, `printcomb2`, `printcombn` had irrelevant Unicode objectives corrected.
- Quest 03: 21 string/rune READMEs enriched.
- Quest 04: 11 slice/higher-order READMEs enriched.
- Quest 05: 24 list/tree READMEs enriched. `btreetransplant` and `btreedeletenode` examples reference `BTreeSearchItem`; check whether the missing helper exists in the authoritative curriculum. Do not fabricate an official exercise.
- Quest 06: 9 algorithms READMEs enriched; corrected quest link formatting and synchronized index with conceptual order. Its `enigma`, `comcheck`, `doop` placement may cross-reference other quests.
- Quest 07: 8 CLI/filesystem READMEs enriched, guide/index synchronized. `cat` and `ztail` original examples contain inconsistencies; retain source and independently verify official expected behavior.
- Quest 08: 4 READMEs enriched, **provisional** grouping. `printwordstables`, `sortwordarr`, `advancedsortwordarr`, `abort` likely fit earlier string/slice quests. Do not move directories without an audit of links, indexes and prerequisites.

### Fourteen main paths and tracks — queued, not yet reorganized in this phase

1. 01 — Imperative (Go): **62**
2. 02 — Architecture (Rust): **20**
3. 03 — Full Stack (JavaScript): **29**
4. 04 — Algorithm: **9**
5. 05 — AdminSys: **17**
6. 06 — Inner Ring: **22**
7. 07 — Architecture Outer Branch: **14**
8. 08 — Full Stack Side Branch: **9**
9. 09 — Artificial Intelligence: **27**
10. 10 — Video Games: **25**
11. 11 — Mobile & Applications: **28**
12. 12 — Cybersecurity: **25**
13. 13 — Blockchain & Crypto: **10**
14. 14 — Cloud DevOps: **47**

These are the user's planning counts; independently verify before treating them as immutable exercise-folder totals.

## 3. Current validation evidence

- GitHub Actions workflow: `.github/workflows/validate-curriculum.yml`; triggers on the active branch. It runs:
  - `python3 scripts/validate_curriculum.py` — quest membership, order consistency, index links and selected exercise links;
  - `python3 tools/validate_piscines.py --strict` with `set -o pipefail` — README coverage and broader local Markdown links/assets.
- **Most recent pre-handoff success:** run [41955790596](https://github.com/Vict1111-code/learning-platform/actions/runs/41955790596) on `b1adb513`; both stages passed. This is evidence for that commit, not a guarantee that a later commit passes.
- Across all eight Piscines, the parent `QUESTS.md` lists matched their quest README sequences; now 43 quests / 404 exercises after Rust recovery.
- Nine recovered `Branch-AI` data/image assets had byte-identical Git blob SHAs in a direct complete-tree comparison. A tenth asset, the NumPy wine-quality CSV, was also independently matched against its original `Branch-AI` blob.
- Original S&P 500 `sp500.csv` and `stock_prices.csv` were found in `Vict1111-code/Branch-AI`; two historical archive copies of each have matching blob SHAs. The large originals are linked from the backtesting README rather than embedded in the curriculum.
- Repaired CI-detected relative links and missing assets, including JS Docker guidance, Rust scalar dependency, Flutter Secure Notes, AI files, and additional local resource links.
- **Structural CI success is not a certification of all external URLs, assessment/audit behavior or learning-path accuracy.**

## 4. Primary source-of-truth files

Read these before changing structure or reporting a completed audit:

- `curriculum/AGENT.md` — this continuously maintained handoff.
- `curriculum/00-Piscines/VALIDATION-REPORT.md` — detailed evidence, historical checks, limitations and remaining verification.
- `curriculum/00-Piscines/ASSET-PROVENANCE.md` — recovered original blobs, third-party datasets and synthetic samples.
- `curriculum/00-Piscines/QUALITY-GATES.md` — evidence ledger for external URLs, exact source/audit comparisons and prerequisite placement; update alongside the relevant gate.
- `curriculum/00-Piscines/QUEST-REDESIGN.md` — original redesign remit.
- `curriculum/00-Piscines/RESOURCES.md` — curated study resources (not an exhaustive live-link audit).
- `curriculum/00-Piscines/piscine-go/QUESTS.md` and each other `piscine-*/QUESTS.md` — learner-facing main indexes.
- `scripts/validate_curriculum.py`, `tools/validate_piscines.py`, `.github/workflows/validate-curriculum.yml` — automated checks.
- Original source archives: `Vict1111-code/01edu_public`, `Vict1111-code/Branch-AI`; authoritative official subjects when available: `01-edu/public`. Confirm each source path before writing that it is official or unchanged.

## 5. Non-negotiable editorial and engineering rules

1. **Preserve originals.** Do not silently rewrite original task instructions or audits for convenience. Append clear editorial guidance; if adapting obsolete Gitea URLs or course-only datasets, label the adaptation prominently and preserve an unaltered historical source appendix.
2. **Verify dependencies.** Prefer the actual source and audits over speculation. Distinguish a confirmed requirement, an editorial recommendation and an unresolved assumption.
3. **No invented files/links.** Check source asset existence; identify placeholders and fixture substitutions explicitly. Do not pass synthetic data off as authentic coursework.
4. **Keep placement consistent.** When moving an exercise, atomically update quest guides, root `QUESTS.md`, prerequisites, relative links and navigation; validate afterward. Never confuse a renamed/moved directory with a genuinely new original exercise.
5. **Enrich specifically.** Each README must have accurate technical concepts, prerequisites, expected results, edge cases, and relevant credible resources. Do not repeat generic template text across unrelated exercises.
6. **Never overclaim verification.** Differentiate directory counts, README-section checks, Git blob comparisons, link CI, live URL tests and actual task execution. Report exact branch/commit/run IDs.
7. **Work on `feat/piscine-progressive-quests`.** Do not merge to `master` without the user's approval. Avoid editing production code or unrelated repositories.
8. **Update this AGENT.md at the end of EVERY implementation batch**, including corrections, commits, newly discovered defects, current remaining tasks, and the first concrete next action. Prefer a concise cumulative log rather than rewriting earlier verified history. When multiple commits are needed, the final commit of the batch should update this file, then verify the resulting CI run.
9. **Respect sources and licenses.** Prefer linking large datasets to verified original archives; document provenance and license assumptions, especially where third-party substitution is involved.

## 6. Remaining work — prioritized, actionable queue

### P0 — Finalize Piscines before announcing completion

- [ ] Audit external URLs in all current README files and `RESOURCES.md` (HTTP responses, redirects, stale hosts, offline fixtures); preserve historical URLs in historical appendices while fixing current learner-facing links.
- [ ] Cross-check restored original source statements, audit files, resource blobs and dependency names against the authoritative archive, beyond presence checks and the 9+1 spot-verified original assets.
- [ ] Verify datasets end-to-end for required schema/content. `movie-list/movies.json` is explicitly synthetic; locate an official equivalent if possible. Backtesting S&P 500 originals are linked, not locally embedded.
- [ ] Resolve Go Quest 08 provisional placement; review Go Quest 06 CLI placement and Rust trait prerequisites. Revalidate all cross-links after any move.
- [ ] Continue semantic exercise-by-exercise audit of JS, Rust, AI, Flutter, Blockchain, UI and UX; repair generic objectives and broken resources.
- [ ] Verify the original counts/catalog after adding `lalgebra_scalar`; distinguish 403 original reorganized folders from 404 current exercises.
- [ ] Review the whole diff and open a pull request for review **without merging** once validation and editorial checks are complete.

### ACTIVE — Architecture (Rust) path reconstruction started 2026-11-05

- [x] Inspect the actual `curriculum/02-Architecture-Rust` tree: **six parent projects + two `0-shell` extensions = eight canonical project subjects**. The older figure **20** is a planning count without a confirmed named list; historical category table says **6 projects | 19 files**, not 19 subjects.
- [x] Individually compare all eight source instruction READMEs and eight original canonical audit READMEs to `01-edu/public@master/subjects/<path>/`: **16/16 exact matches** before edits. The original `rt/raytrace.png` Git blob also matches.
- [x] Create [`02-Architecture-Rust/QUESTS.md`](./02-Architecture-Rust/QUESTS.md) with six editorial quests spanning 0-Shell, low-level HTTP, Filler, Smart Road, ray tracing and multiplayer FPS. This does **not** represent verified official Galaxy unlock order. Leave all physical folders intact.
- [x] Enrich **3/8** project READMEs: `0-shell`, `0-shell/scripting` and `0-shell/job-control`. Each now has prerequisites, Skills/Tech Stack/Concepts, implementation milestones, audit-derived test checks and curated documentation.
- [x] Document important difference between base `0-shell` no-external-binaries/no-redirection requirements and advanced job-control/scripting examples; do not silently revise their original contract.
- [x] Create `02-Architecture-Rust/SOURCE-MANIFEST.json` pinned to official tree `cf255dd85e85da3dfd55aee4873c89b25c14b04c` for **8 source statements, 8 canonical audits, 1 original image**.
- [x] Add `scripts/validate_architecture_sources.py` to GitHub Actions workflow. **[Run 41965484737](https://github.com/Vict1111-code/learning-platform/actions/runs/41965484737) passed** with source hashes verified.
- [x] Add `02-Architecture-Rust/VALIDATION.md` and link original catalog to new roadmap.
- [x] Enrich `localhost` and `filler` following exact official source/audit comparison (4/4 files matched before editorial additions).
- [ ] Enrich remaining **3/8** Architecture projects: `smart-road`, `rt`, `multiplayer-fps` (5/8 now enriched).
- [ ] Add Architecture structural/link/sections CI, inspect original assets and legacy audit variants, validate external URLs and prerequisites, and reconcile `20` using an authoritative **named** Galaxy list.
- **Immediate next action:** compare and enrich `smart-road`, `rt`, and `multiplayer-fps` against their official source/audits, verify asset and dependency paths, then implement Architecture-specific structural/link validation. Keep preserving original Filler's historical cross-track link while offering the working editorial link. Update this AGENT file last.

### ACTIVE — Imperative (Go) path reconstruction started 2026-11-05

- [x] Inspect actual `curriculum/01-Imperative-Go` directory. It contains **six base projects and 17 nested extensions = 23 source projects**. The earlier 62-subject planning figure does **not** establish 39 named missing subjects; the historical root README reports 61 **files**, not 61 subjects. See `01-Imperative-Go/CATALOG-RECONCILIATION.md`.
- [x] Create [`01-Imperative-Go/QUESTS.md`](./01-Imperative-Go/QUESTS.md), organizing the 23 verified projects into six conceptual quests **without physically moving** their directories or breaking inherited links.
- [x] Compare six base project original READMEs (`go-reloaded`, `ascii-art`, `ascii-art-web`, `groupie-tracker`, `lem-in`, `forum`) to `01-edu/public@master`: six exact original-text matches before editorial enrichment.
- [x] Restore official shared `01-Imperative-Go/good-practices/README.md` to satisfy existing source-relative references; treat as resource, not new exercise.
- [x] Add source-specific prerequisites, skills, milestones, independent test matrix and primary learning resources to `go-reloaded/README.md`, leaving the original instruction/audit unmodified.
- [x] Update `01-Imperative-Go/INDEX.md` to point to the progressive navigation guide.
- [ ] Verify all 17 extension source texts, available audit files, local assets and external URL dependencies.
- [x] Enrich `ascii-art` and all five extensions; compare six official instructions and six public audit README texts exactly before editing; restore three original banner files with verified Git blob SHAs.
- [x] Enrich `ascii-art-web` plus `stylize`, `export-file`, `dockerize`, after verifying all four source instructions and audits against official 01edu (8/8 exact text matches before enrichment).
- [x] Enrich `groupie-tracker` with `visualizations`, `search-bar`, `filters` and `geolocalization`; verify all five official original statements and all five public peer audits exact (10/10 matches before enrichment).
- [x] Verify `lem-in` original source, peer audit and embedded example corpus (3/3 exact official text matches before enrichment), and append its graph, scheduling and audit-derived learning guide.
- [x] Enrich `forum` and all five extensions after exact comparison of six original statements and six public audits (**12/12 matches**); verify 12 original relative links.
- [x] Enrich all **23/23 currently located Imperative Go projects**. This is not the same as certifying the proposed 62-subject catalog.
- [x] Add `scripts/validate_imperative_go.py` and call it in the curriculum GitHub Actions workflow; the new validator passed on [run 41962473373](https://github.com/Vict1111-code/learning-platform/actions/runs/41962473373) (commit `f44343e`) after normalizing the Go Reloaded guide heading.
- [x] Reconcile the 6 parent/17 extension/23 subject breakdown against legacy file counts and record the ambiguous 62 planning figure. See `01-Imperative-Go/CATALOG-RECONCILIATION.md`.
- [ ] Verify remaining external links, assessment semantics, original assets and the authoritative **named** Galaxy placement; no production learner solutions have been executed.
- [ ] Obtain an authoritative **named** Galaxy map/export if the proposed 62-subject number must be verified. Do not assume 39 missing subjects from the unsupported arithmetic.
- [ ] Extend CI coverage to path `01-Imperative-Go` and verify dependency links.
- [ ] Continue pending Piscine semantic/URL gates in a separate audit batch; structural CI passing remains independent.

**Immediate next action:** finish individual live verification of the remaining Imperative Go editorial links using the URL inventory, prioritize any stale domains and the inaccessible original Groupie Tracker API, then investigate the 11 non-identical legacy audit variants and named Galaxy placement. Preserve original source and verify CI each batch.

### P1 — Extend the same method to the 14 paths/tracks

Reconstruct each path in the order and counts listed above, respecting the original Galaxy concepts and prerequisites, source/audit preservation, quest learning roadmaps, curated resources and CI checks. Record progress here per path.

## 7. Exact pickup procedure for any new agent or chat

1. Open this file and `VALIDATION-REPORT.md`; fetch the latest state of `feat/piscine-progressive-quests` from GitHub. Do not assume the latest commit is the one shown in this file.
2. Inspect recent commits and GitHub Actions runs, especially failures; update the last confirmed passing run only when it is actually successful.
3. Select the first incomplete item from Section 6. Read the relevant exercise originals and audit specifications *before* changing them.
4. Implement verified improvements directly in the feature branch, not merely as a suggestion.
5. Run or inspect both validation stages and verify new files/links; record unresolved issues and exactly what was tested.
6. **Update `curriculum/AGENT.md` as the final implementation step** with progress, evidence, latest commits, next action and remaining blockers.
7. Give the user a brief change summary and GitHub commit/file links; no claim of completion until checks support it.

### Example future handoff entry format

```md
### YYYY-MM-DD — <short batch title>
- Changed: <specific files and why>
- Source/provenance: <archive paths, citations, expected hashes if relevant>
- Commit(s): <full SHA(s)>
- Validation: <exact commands or Actions run and result; say pending if not done>
- Blockers: <remaining missing material>
- Next: <one concrete, unambiguous implementation task>
```

## 8. Implementation log (append newest entries below)

### 2026-11-05 — Architecture Rust Localhost and Filler learning guides
- **Original-source verification:** Compared `02-Architecture-Rust/localhost/README.md`, `filler/README.md` and both canonical `audit/README.md` files with official `01-edu/public@master`: **4/4 exact source/audit matches** before enrichment.
- **Localhost:** Appended prerequisites, Skills/Tech Stack/Concepts, milestones and an audit-derived validation matrix for one-thread epoll/nonblocking HTTP/1.1, chunked requests, GET/POST/DELETE, sessions, CGI, config, multi-port/host support, file uploads, error responses and stress tests. Original allowed-crates restrictions retained.
- **Filler:** Appended board/piece parsing, exactly-one-self-overlap placement, zero enemy overlap, boundary checks, output protocol, mandatory unit tests, Docker setup and specified audit bot matchups.
- **Dependency correction without original rewrite:** The historical Filler `../ascii-art-web/dockerize/README.md` relative link is broken *in Architecture*, because the source project belongs to `01-Imperative-Go`. Appended a working editorial cross-track link to `../../01-Imperative-Go/ascii-art-web/dockerize/README.md`. Original task source/audit preserved.
- **External checks:** RFC 9112 and Rust TcpListener official documentation opened; original `https://assets.01-edu.org/filler/filler.zip` did not yield a retrievable archive through the web checker, so current engine download/runtime was **not confirmed**.
- **Progress:** **5/8** Architecture project READMEs enriched; remaining `smart-road`, `rt`, `multiplayer-fps`.
- **Commits before AGENT handoff:** `b11e7807` localhost, `c41f6f91` filler, `ed1195c0` Architecture VALIDATION update. The first two CI runs passed; verify the next run for this AGENT commit.
- **Next:** source-specific enrichment for remaining three Rust projects and dedicated path structural/link verification, accounting for preserved historical source links.



### 2026-11-05 — Architecture Rust started, first three guides, and source-integrity CI
- **Inventory:** Six canonical parents (`0-shell`, `localhost`, `filler`, `smart-road`, `rt`, `multiplayer-fps`) and two nested 0-Shell extensions (`scripting`, `job-control`) = **8 verified subjects**. The old 20 planning count and 19-file root category count are **not** 20 verified projects.
- **Source verification:** All eight project instruction files and eight peer audit READMEs directly matched the official `01-edu/public@master` source (**16/16 exact**) before modifications; raytrace image matched official blob SHA `891bdfe56a2586a7156ffd80f415d5de75a22b71`.
- **Implemented:** `02-Architecture-Rust/QUESTS.md` six-quest navigation, task-specific guides for 0-Shell, scripting, job control, `SOURCE-MANIFEST.json`, `scripts/validate_architecture_sources.py`, GitHub Actions provenance step, updated `INDEX.md`, and `VALIDATION.md`.
- **Nuance:** Base shell forbids spawning binaries or requiring pipes/redirections, while job-control extension examples demonstrate more advanced shell execution. Editorial guides preserve and call out this distinction without changing source grading text.
- **Git commits before this handoff:** `52e7042` QUESTS, `fe50d1b` shell, `dda3819` scripting, `73d117d` job control, `7d9dc1e` source manifest, `c383af9` validator, `a98a2bb` CI, `f10411f` index, `3e4c68a` validation report. [CI run 41965484737](https://github.com/Vict1111-code/learning-platform/actions/runs/41965484737) **success**.
- **Remaining:** enrich five Rust subjects, establish architecture-specific link/section CI, verify external URLs and audits' semantic contracts, and check named Galaxy map. No Rust student solutions have been compiled or executed.
- **Next:** `localhost` and `filler` source-specific enrichment, then remaining three advanced subjects, with this handoff updated after every batch.



### 2026-11-05 — Imperative Go editorial URL inventory and critical link corrections
- **Inventory:** Added `scripts/audit_imperative_links.py` and integrated it in `.github/workflows/validate-curriculum.yml`. It extracts Markdown HTTP(S) links from the reconstructed **editorial** parts of all 23 Imperative project READMEs, deduplicates URLs and lists affected project paths. First successful CI run [41964565829](https://github.com/Vict1111-code/learning-platform/actions/runs/41964565829) reported **60 unique editorial URLs**. This script does not perform live network verification.
- **Manually verified sample:** Official Go net/http, Go testing, Docker build/labels, GitHub OAuth, MDN web forms, and Nominatim Search/policy URLs were retrievable. The historical `groupietrackers.herokuapp.com/api` remains inaccessible in the web checker, and the previously linked `01-edu/groupietrackers-api` GitHub URL returns 404.
- **Corrections:** Updated only editorial content in `groupie-tracker/README.md`, removing the unsupported claim that the 404 GitHub repo is an available source, and linked the verified original 01edu subject instead. In `groupie-tracker/geolocalization/README.md`, replaced browser *device geolocation* docs with *forward geocoding* reference and added Nominatim policy constraints. Original task prefixes and canonical audits remain unchanged.
- **Evidence:** Created `01-Imperative-Go/EXTERNAL-LINK-REVIEW.md`; updated `01-Imperative-Go/VALIDATION.md`. Changes before handoff: `b828e3c` inventory script; `b231c1a` CI; `038d370` Groupie correction; `5dd9759` geocoding correction; `50fe6bf` link report; `e6d721d` validation notes.
- **Still open:** Remaining editorial URLs require live testing; original historical links are a separate audit; no verified equivalent live Groupie Tracker API/data source. Complete legacy `audit.md` variant review and named Galaxy prerequisites.
- **Next:** run live checks on the remaining editorial URL list, prioritizing obsolete or unstable domains; record results without changing historical source text. Recheck source integrity and structural CI.



### 2026-11-05 — Pinned official Imperative source and audit integrity in CI
- **Implemented:** `01-Imperative-Go/SOURCE-MANIFEST.json` pins official `01-edu/public@master` Git blob hashes from complete tree `cf255dd85e85da3dfd55aee4873c89b25c14b04c` for **23 project instruction READMEs, 23 canonical audit READMEs and five original assets/references**.
- **Added:** `scripts/validate_imperative_sources.py` checks the historical README prefixes separately from appended editorial learning guides, verifies audits byte-for-byte, and checks three original ASCII banners, Lem-in examples and the good-practices source prefix. It uses Git blob SHA-1 and runs offline.
- **CI:** Integrated the provenance checker into `.github/workflows/validate-curriculum.yml`. Initial run `41964059141` flagged the good-practices document because its known editorial appendix was included in the hash; corrected the checker in `07903299b`. **Run [41964161328](https://github.com/Vict1111-code/learning-platform/actions/runs/41964161328) passed** with source/asset verification active.
- **External resource sample:** Official Go net/http and current Docker build guidance opened successfully. Historical `groupietrackers.herokuapp.com/api` was inaccessible in the verification browser. Direct GitHub API lookup for a formerly indexed `01-edu/groupietrackers-api` repository returned 404; a searchable historical page is not evidence of current accessibility.
- **Documentation:** Updated `01-Imperative-Go/VALIDATION.md` with checks, failure/fix, and unresolved live API issue. Related commits: `d22cbed` manifest, `a0f85b8` checker, `d023b34` workflow, `0790329` fix, `38ce147` report.
- **What remains:** Full learner-facing external URL inventory; resolve data/API availability without altering original Groupie audit contracts; examine 11 historical audit variants for provenance; confirm named Galaxy order. There are still **23/23 source-confirmed subject guides**, but this is not runtime/semantic certification.
- **Next:** inventory and individually test remaining external resource URLs in all 23 Imperative READMEs, preserving historical source links; then complete prerequisite and original audit-variant review.



### 2026-11-05 — Imperative Go catalog and legacy file count reconciliation
- **Verified:** The source repository root README labels Imperative Go **6 Projects | 61 Files**, not 61 projects/exercises. The current reconstructed tree contains exactly **23 subjects** (six main projects + 17 extensions); 23 canonical project READMEs and 23 canonical `audit/README.md` files. Both Git trees (`learning-platform` and `01edu_public`) were fetched, and the present Imperative directory was enumerated.
- **File-count breakdown:** The current path has **68 tracked files** (23 subject READMEs, 23 canonical audits, 11 legacy `audit.md`, two example README corpora, two example PNGs, three restored ASCII banner TXT files, one shared good-practices reference and three top-level editorial/index MDs). Removing six reconstruction additions yields **62 preexisting/legacy-category files including INDEX.md**, close to the old root table's reported 61 files. This **does not prove** the user's earlier `62` planning count was a file count; no authoritative named 62-subject list has been found.
- **Audit variants:** Compared all 11 legacy `audit.md` files against corresponding canonical `audit/README.md` files. **0/11 exact matches**, even after trimming or whitespace normalization. The `forum/image-upload` legacy version contains a specific linked image test whereas the canonical source uses a generic >20-MB image. Preserve both; do not automatically delete duplicates or overwrite verified official audit text.
- **Changes:** Created `01-Imperative-Go/CATALOG-RECONCILIATION.md`; clarified counts in `INDEX.md`, `QUESTS.md`, `VALIDATION.md` and root `README.md` without rewriting the historical table. Updated this AGENT handoff.
- **Prior commits:** `aa1ea3c` catalog evidence, `a25f94a` index, `c41fee0` quest guide, `2dbd764` audit comparison, `fe6e6b4` validation notes, `3834cb6` root clarification. CI for latest AGENT commit remains to be checked.
- **Current interpretation:** **23/23 imported subject guides enriched**, not a verified 23/62 completion rate. The supposed 39-gap is **unsubstantiated** until 39 actual subject names are provided by an authoritative Galaxy catalog.
- **Next:** automate original-source text preservation and asset provenance tests for the 23 paths; systematically verify current learner-facing URLs, with focus on Groupie Tracker API; finish audit variant provenance and final placement validation.



**Count supersession note (2026-11-05):** Older log entries below mentioning “39 missing subjects” were hypotheses based on subtracting 23 from a planning figure of 62. The catalog reconciliation above **does not support any list of 39 missing named subjects**. The historical root project table instead labels its count of 61 as **files**, not subjects. Preserve earlier log entries as history, but use the reconciled interpretation in current actions.



### 2026-11-05 — Forum six-subject enrichment and dedicated Imperative CI
- **Source integrity:** Original Forum project plus `authentication`, `image-upload`, `moderation`, `advanced-features`, `security` READMEs and their six public peer audits were fetched from `01-edu/public@master`. All **12/12 full-text matches** before editing. All **12 original relative Markdown links** resolve. Audits and original task text were left intact.
- **Editorial additions:** Added source-specific prerequisites, technical concepts, implementation milestones, audit-derived tests and learning resources to the six README files. Explicitly distinguished base Forum session/auth requirements from Google+GitHub OAuth, 20-MB JPEG/PNG/GIF uploads, four-role moderation, activity/notifications and TLS/rate limiting. One-way password hashing is a secure recommendation rather than an edit of the historical word "encryption".
- **Progress:** **23/23** currently located Imperative-Go project READMEs are enriched. The older **62** planning count is still unreconciled; **do not report the 62 as complete**.
- **Structural CI:** Created `scripts/validate_imperative_go.py` and wired it into `.github/workflows/validate-curriculum.yml`. First run `41962397897` found the older `go-reloaded` heading; corrected it with `f44343e`. [CI run 41962473373](https://github.com/Vict1111-code/learning-platform/actions/runs/41962473373) succeeded with the new three-stage workflow. The next report commit's CI may still be pending.
- **Evidence file:** `01-Imperative-Go/VALIDATION.md` records the Forum checks, exact-link results, and CI failure/fix, while documenting unverified runtime, content and external URLs.
- **Commits prior to this AGENT handoff:** `2a1f512` Forum base, `c9b0d7e` authentication, `4bb423b` image upload, `08d6769` moderation, `d6dc6d2` advanced features, `6ee9622` security, `7d88a63` validator, `8429ff0` workflow, `f44343e` fix, `d18a8c6` report.
- **Next:** map the authoritative Imperative/Galaxy project catalog to the 23 existing paths and identify the 39-item planning discrepancy without inventing subjects; run comprehensive external URL and source asset checks.



### 2026-11-05 — Lem-in source, peer audit and graph-learning guide
- **Verified:** `01-Imperative-Go/lem-in/README.md`, `audit/README.md`, and `examples/README.md` were all full-string matches with `01-edu/public@master/subjects/lem-in/` before editorial enrichment (**3/3 exact**). Relative good-practices and example links resolve; original audit and examples were not modified.
- **Added:** `lem-in/README.md` now includes graph parsing/validation, BFS/route planning prerequisites, multi-ant scheduling, output contract, independent verification, corner cases, documentation links and the audit's precise performance/turn-bound checks. The example input corpus is contained in Markdown, not standalone `.txt` files.
- **Audit specifics:** examples 00–05 have maximum turns 6/8/11/6/6/8; bad examples require `ERROR: invalid data format`; examples 06 (100 ants) and 07 (1,000 ants) have source audit performance bounds 1.5 and 2.5 minutes. These limits are **documented**, not empirically tested here.
- **Evidence and commits:** `fe8f540f` learning enrichment; `e26ee448` validation report. Source integrity is confirmed but no ant simulation was built or benchmarked.
- **Progress:** **17/23** presently known Imperative projects enriched; **6 Forum subjects** remain. The originally proposed 62-subject count is still unreconciled (23 located).
- **CI:** Existing GitHub workflow predominantly tests Piscines; inspect the new commit's run independently and add Imperative-specific validation in a later batch.
- **Next:** read six Forum sources and audits, validate their security and dependency requirements, enrich each, then extend CI to the Imperative path.



### 2026-11-05 — Groupie Tracker source audit and five-subject enrichment
- **Source/audits:** Compared all five Groupie Tracker original `README.md` files and five `audit/README.md` files to `01-edu/public@master/subjects/groupie-tracker[/extension]/`. All **10/10 exact full-text matches** before editorial guidance; audits were not edited.
- **Implementation:** Appended individual prerequisite, Skills/Tech Stack/Concepts, milestone, test and resources sections to `groupie-tracker`, `visualizations`, `search-bar`, `filters`, `geolocalization`. Internal relative links and known source images (`searchExample.png`, `filters_example.png`) resolve in the feature-branch tree.
- **API blocker:** Original `https://groupietrackers.herokuapp.com/api` and `/api/artists` were inaccessible to the verification tool; status **unconfirmed**, not established permanently dead. Found official `01-edu/groupietrackers-api` project describing the artist/location/date/relation model; no equivalent live server or local runtime dataset validated. Preserve original API expectations and audit values until an authoritative alternative is verified.
- **Progress:** **16/23** existing Imperative subjects enriched; seven remaining (`lem-in`, `forum` and five forum extensions). The earlier 62-subject catalog remains unresolved.
- **Commits before this handoff:** `56ed89aa` base, `d825661c` visualizations, `00da16ae` search, `b58bfe81` filters, `595c746f` geolocalization, `e7ddbb2b` validation report.
- **Limitations:** Source/audit text integrity verified; live API, runtime output, exhaustive external URLs, 39-subject discrepancy and dedicated Imperative CI remain unverified. Check the latest AGENT commit's GitHub Actions outcome independently.
- **Next:** source/audit comparison and detailed enrichment of `lem-in`; then six Forum subjects and dedicated Imperative CI.



### 2026-11-05 — ASCII Art Web and three extensions audited and enriched
- **Originals:** Directly compared `ascii-art-web`, `stylize`, `export-file` and `dockerize` READMEs plus their four `audit/README.md` files against `01-edu/public@master/subjects/ascii-art-web[/extension]/`. All **8/8 exact original-text matches** before enrichment; original audits not modified.
- **Link/asset verification:** All **11 relative Markdown source links** in these four READMEs resolved in the current feature-branch Git tree, including banner files, parent ASCII Art and the shared good-practices resource. No learner application templates/server exist yet, as these are specifications rather than solutions.
- **Enrichment:** Each of the four README files now has its own prerequisites, skills and concepts, implementation milestones, audit-derived acceptance checks and learning resources. Core HTTP GET/POST and status codes; CSS usability; mandatory file-export headers; Dockerfile/image/container/metadata are differentiated.
- **Evidence:** Updated `01-Imperative-Go/VALIDATION.md` with the eight exact source/audit comparisons, link results and outstanding runtime tests. **11/23** currently present Imperative subjects have individualized guides; **12** remain.
- **Commits before this handoff:** `e979c730` (base), `4e078b2c` (stylize), `3d21e81b` (export), `de9e18d2` (dockerize), `89761ae2` (validation).
- **Unverified:** Actual Go HTTP integration, CSS runtime, container build, exhaustive external URL reachability and missing 39-subject catalog reconciliation. Existing GitHub workflow primarily validates Piscines, not the Imperative Go path.
- **Next:** review five Groupie Tracker README/audit pairs and API availability, add individual guides, then extend automated Imperative structural validation.



### 2026-11-05 — ASCII Art and five extensions verified and enriched
- **Source verification:** Compared all six ASCII Art source READMEs and all six corresponding audit READMEs against `01-edu/public@master/subjects/ascii-art[/extension]/`. **12/12 exact full-text matches** before enrichment; original audits were not modified.
- **Restored original assets:** `ascii-art/standard.txt` (SHA `77f3ea44e1ef356a71ad2891e68c365923945245`), `shadow.txt` (SHA `d7cdb43a5b2b95e5a8802a71b33fb653716993e1`) and `thinkertoy.txt` (SHA `725d71eaf76504f63d6bdf297fb9a70306196a55`). All three were absent initially; restored directly from official 01edu and rechecked Git tree blob SHAs (3/3 exact).
- **Enrichment:** Appended source-specific prerequisites, Skills/Tech Stack/Concepts, implementation milestones, independent test cases and resources to `ascii-art`, `fs`, `output`, `color`, `justify`, `reverse`. Historical instructions and audits retained. 7 of the existing 23 Imperative project subjects now contain reconstructed learning guidance.
- **Evidence:** Added `curriculum/01-Imperative-Go/VALIDATION.md`, separating source/audit checks, blob verification and incomplete runtime/semantic tests.
- **Commits before AGENT update:** `1bd3f1f`, `ab1dc49`, `b88cc53` (banner restores); `9c49877`, `6471805`, `f67be94`, `492b3a0`, `9a07796`, `d008a1f` (README enrichment); `74dc43d` (validation report).
- **Validation limitation:** File and source integrity established; no renderer executable was run, external URLs are not exhaustively verified, and dedicated Imperative CI is still missing. Check GitHub Actions run for this AGENT commit independently.
- **Next:** inspect `ascii-art-web` and its three optional extensions, audits and HTTP/template/asset dependencies; enrich those four READMEs and extend Imperative-specific validation.



### 2026-11-05 — Started the 01 Imperative (Go) curriculum path
- Changed: created `01-Imperative-Go/QUESTS.md`, restored `01-Imperative-Go/good-practices/README.md`, enriched `go-reloaded/README.md`, and linked the roadmap from `01-Imperative-Go/INDEX.md`.
- Exact inventory: six base projects (`go-reloaded`, `ascii-art`, `ascii-art-web`, `groupie-tracker`, `lem-in`, `forum`) and 17 actual nested project extensions, totaling **23** existing subject folders; 62 is still a **planning count** and requires reconciliation. The reference-only `good-practices` directory is excluded.
- Verified source: six main project README texts matched the corresponding `01-edu/public@master/subjects/<project>/README.md` before edits. The preserved `go-reloaded` source was enriched by **appending** editorial guidance; its existing `audit/README.md` was inspected but not changed.
- Placement: navigation-only six-quest order: Go Reloaded → ASCII Art/variants → Lem-in graphs → ASCII Art Web/variants → Groupie Tracker/variants → Forum/variants. This is editorial prerequisite ordering, not a claim of official unlock sequence. Existing folders have **not** moved.
- Commits before handoff: `bacdb511` official good-practices; `37b676c2` progressive 23-project guide; `d307cc66` Go Reloaded enrichment; `817cf430` project index navigation.
- Validation: GitHub source files inspected and committed; not yet covered by existing Piscine-only validator. External API/banner/assessment checks and the missing 39-subject reconciliation are outstanding; check current CI for this AGENT commit.
- Next: verify ASCII Art parent and first extension against authoritative texts/audits, validate banner files, append correct learning sections and extend the path validation rules.



### 2026-11-05 — Go Quest 01 original-source preservation and URL check
- **Verified source:** all **19/19** Quest 01 official public instruction blocks were located in the reconstructed READMEs after restoring the previously omitted original Gitea Introduction appendix. Re-fetched the restored file and confirmed it contains the official instruction text verbatim. For all 19 exercise names the exact public `01-edu/public@master/subjects/<name>/audit/README.md` paths were queried; no audit file was found at those paths. Do not infer absence of official/private grading audits.
- **Verified URLs:** GitHub CLI/authentication docs; official Go specification/build reference; jq manual redirect; the pinned `akabab/superhero-api@0.3.0/api/all.json` CDN dataset, which was retrievable. The unversioned GitHub Pages dataset endpoint was inaccessible to the checker, not definitively broken. Requests for selected GNU Coreutils/Findutils pages timed out, so leave those in the unverified list.
- **Changed:** `introduction/README.md` (restored verbatim historical Gitea source); the adapted `to-git-or-not-to-git`, `who-are-you`, `cl-camp4` READMEs (preferred pinned JSON endpoint, canonical jq manual). Expanded `00-Piscines/QUALITY-GATES.md` and `00-Piscines/VALIDATION-REPORT.md`.
- **Commits before this handoff:** `af8c29c` (Introduction preservation); `73ae87a`, `b3c50d8`, `14a036a` (jq URL corrections); `85fff1b`, `a115361`, `92c9193` (pinned JSON); `fd7e736` (evidence ledger); `4d997dd` (validation report).
- **Validation:** Source inclusions and the re-fetched Introduction were verified; external URL checks were partial. CI for the latest handoff commit must be inspected separately, and an exhaustive link check has not been performed.
- **Next:** start the analogous source-text and public-audit-path comparison for **Go Quest 02**, then move through Go Quests 03–07; inventory and verify remaining learner-facing links in batches. Keep modern adaptations distinct from verbatim original text.



### 2026-11-05 — Focused three-gate audit and source-preservation review
- Changed: `curriculum/00-Piscines/RESOURCES.md` now links to the canonical `https://docs.flutter.dev/resources` rather than a redirect; Go Quest 08 guide now documents source-verified dependencies and editorial placement alternatives. Created `curriculum/00-Piscines/QUALITY-GATES.md`; expanded `VALIDATION-REPORT.md`.
- External links checked: official Go specification, `slices.SortFunc` reference, canonical jq manual and its legacy redirect, Flutter learn/resources and older Flutter samples redirect, and the official `01-edu/z01` repository. **Partial URL sample only**; most external URLs remain unchecked.
- Semantic source comparison: `printwordstables`, `sortwordarr`, `advancedsortwordarr`, `abort` — **4/4 historical instruction blocks exactly match** the corresponding `01-edu/public@master` subjects after trimming trailing whitespace. No public `audit/README.md` exists at those four precise official locations; private grading criteria may exist.
- Placement: source-confirmed dependency sequence is `splitwhitespaces` → `printwordstables`, `sortintegertable` → `sortwordarr` → `advancedsortwordarr`, with `compare` also required by the advanced sort usage. Median exercise `abort` depends on comparison/ordering but not necessarily slices. These are **proposed placements only**; Quest 08 directories remain unchanged.
- Commits before this AGENT update: `0ac1119` (Flutter resource), `19000c1` (Quest 08 source/dependency findings), `38a82bc` (QUALITY-GATES), `90f1bd0` (validation report).
- Validation: Files updated in the working feature branch; latest **post-batch GitHub Actions result must be checked**. Structural CI passing cannot certify the three editorial gates.
- Remaining: verify all current learning-resource URLs, compare the other 400 historical exercise texts and available audit materials, complete prerequisite graph and link-safe relocation plan.
- **Next:** audit external URLs for the Go Piscine (including obsolete redirects and historical links), record per-URL evidence in `QUALITY-GATES.md`, then compare Go Quest 01 source/audit texts.



### 2026-11-05 — Initial agent handoff established
- Changed: created `curriculum/AGENT.md` as the durable project brief and mandatory per-batch handoff/update protocol.
- Current branch: `feat/piscine-progressive-quests`. Latest verified pre-handoff CI: run `41955790596`, success on `b1adb51369def51aa0f76e0bbe47ef228a0bf391`.
- Recent verified work: GitHub adaptation of Go Quest 01; per-task enrichment of Go Quests 02–08; strict curriculum and relative-link validation; restored Rust `lalgebra_scalar`; resolved CI errors; recovered AI source assets and linked exact original financial datasets.
- Validation: No new curriculum change in this handoff batch; subsequent CI for the AGENT file commit requires inspection.
- Next: audit external learning URLs and remaining source-vs-substitute dataset equivalence, then continue full semantic and placement review.

### 2026-11-05 — Architecture Rust final three guides and structural gate

- **Branch/scope:** `feat/piscine-progressive-quests`; preserved `master`. Working track: `curriculum/02-Architecture-Rust/`. Eight verified Architecture source subjects in six parent projects and two 0-Shell extensions; the older planning figure **20** is not a confirmed subject count.
- **Implemented:** Added individual editorial learning guides (prerequisites, skills/tech, milestones, audit-derived test matrices, source caveats, resources) to `smart-road/README.md`, `rt/README.md`, `multiplayer-fps/README.md`. All **8/8** Architecture source-confirmed subject READMEs are now enriched. The original statements and `audit/README.md` files are unchanged; historical ray tracing image remains source-pinned.
- **Committed:** `b0cf343` Smart Road; `9bb8b1c` rt; `303755f` Multiplayer FPS; `912a227` structural validator; `633f072` CI wiring; `17960fa` validation evidence; `2ec90b3` quest guide checklist. The present AGENT commit will be additional.
- **New gate:** `scripts/validate_architecture_structure.py`, invoked in `.github/workflows/validate-curriculum.yml`, checks exactly eight source-manifest-listed projects, one appended guide per subject, required educational headings, original audits/source assets and local editorial/quest/index links. Historical broken source links are warnings, not grounds to silently rewrite original text. The separate `scripts/validate_architecture_sources.py` verifies original statement-prefix SHA, audit SHA and raytrace image SHA.
- **Direct file checks:** Rust Piscine `QUESTS.md` and Imperative Dockerize README exist. Original Filler `../ascii-art-web/dockerize/README.md` link is broken after track reconstruction; the editorial fix links `../../01-Imperative-Go/ascii-art-web/dockerize/README.md`. The original `road_intersection` raid is named by Smart Road; its precise placement is not identified in the current Rust Piscine quest index.
- **Legacy audits:** `0-shell/scripting/audit.md` matches its canonical `audit/README.md`; `0-shell/job-control/audit.md` **differs**, notably in example background command (`ls` vs `tar`). Do not silently overwrite either historical variant. The canonical `audit/README.md` is the pinned validator target.
- **External resource sample:** Public web lookup found Netpbm's P3 PPM format docs, the Rust `UdpSocket` documentation, and Ray Tracing in One Weekend. All other learning/source URLs remain to be individually tested for current HTTP reachability/redirects and source license/access constraints.
- **Prerequisite semantics:** Source explicitly names Rust Piscine `road_intersection` as Smart Road predecessor; ray-tracer vector math and Multiplayer FPS UDP/real-time skills are substantive dependencies. `localhost` is a helpful networking predecessor for Multiplayer FPS, **not** proven mandatory by the subject. Source preservation and editorial suggested Galaxy ordering remain distinct.
- **Validation status:** All requested files and workflow wiring are committed. A post-change **GitHub Actions success must be verified separately**; script execution, external links in full, Rust program execution and audit-level acceptance are **not certified** by README updates.
- **Next concrete action:** Inspect the new GitHub Actions run for the latest AGENT commit and fix any failure; then inventory/HTTP-verify Architecture's external sources, locate `road_intersection` in authoritative Galaxy/Piscine source, resolve the Job Control legacy audit discrepancy and complete placement/20-subject reconciliation. Update this AGENT again after the next batch.

### 2026-11-05 — Architecture follow-up: resource audit and prerequisite confirmation

- **Repository/branch:** `Vict1111-code/learning-platform` on `feat/piscine-progressive-quests`; no merge to `master`. Continue following Architecture's eight verified subjects and source-preservation gate.
- **Committed:** `b902a42` added `scripts/audit_architecture_links.py`; `4666c64` wired offline resource inventory into `.github/workflows/validate-curriculum.yml`; `541f7f6` appended the evidence and unresolved items to `curriculum/02-Architecture-Rust/VALIDATION.md`. This AGENT edit will create a further commit.
- **Auditor protocol:** `python3 scripts/audit_architecture_links.py` reports unique URL inventory offline; `python3 scripts/audit_architecture_links.py --check --output architecture-links.json` checks live HTTP HEAD/GET responses, redirect destinations and failures in a bounded thread pool. The optional live mode is not a reliable CI gate because external hosts can block bots or become transiently unreachable. Initial README extraction found roughly **55 distinct external URLs**; verify the exact executed script count before publishing a final number.
- **External evidence:** Official `https://public.01-edu.org/subjects/road_intersection/` works and confirms Smart Road's named conceptual predecessor. Ray Tracing in One Weekend, historical TechTarget UDP guide and Time Fantasy free-graphics page opened via public browser. Time Fantasy asset licensing varies per item. The original Filler ZIP and a Mobile Game Graphics free-stuff page were inaccessible via the checker; **not proven broken**. No exhaustive 55-URL HTTP run has been completed.
- **Critical semantic distinction:** `road_intersection` uses traffic lights and fixed vehicle speed; Smart Road asks for signal-free management and at least three velocity states. They should not share identical audit expectations. The reference is official, but the named prior raid is not found in the reconstructed Rust Piscine `QUESTS.md`, so do not invent a physical local path.
- **Legacy audit integrity:** `0-shell/job-control/audit.md` differs from pinned canonical `0-shell/job-control/audit/README.md` in the example background command (`ls` vs `tar`). The scripting audit variants match exactly. Preserve both Job Control variants pending source-history comparison and keep the canonical audit SHA pinned.
- **CI evidence:** GitHub's available combined-status and commit-workflow queries for `08aa70eb` returned empty lists; **not a verified successful run**. The newly added scripts were committed, not locally executed against a complete private checkout by the assistant. Avoid stating that all tests passed.
- **Next concrete action:** In a proper checkout inspect GitHub Actions and execute `python3 scripts/validate_architecture_sources.py`, `python3 scripts/validate_architecture_structure.py`, `python3 scripts/audit_architecture_links.py`, then `--check --output architecture-links.json` where network access is allowed. Investigate Job Control historical audit variance, catalog `road_intersection` placement and the unsubstantiated Architecture planning figure 20. Update AGENT after each future batch.

### 2026-11-05 — Architecture dual-audit provenance and further integrity checks

- **Work branch:** `feat/piscine-progressive-quests` in `Vict1111-code/learning-platform`; `master` unchanged.
- **Resolved: official Job Control audit variants.** Both `01-edu/public@master/subjects/0-shell/job-control/audit.md` (Git blob `781b3766e9b800e5dc8ea70cf32f2d0d5a5846ac`, starts with `ls`) and `.../audit/README.md` (Git blob `cef148bb71b7ef85ce0ded6973cf8cf1aec0f369`, starts with `tar`) exist upstream; local copies exactly match their respective official SHA. This is a **source-level difference**, not local corruption. Preserve both; don't claim their assessment semantics are identical. Official scripting `audit.md` and `audit/README.md` both have SHA `dfcc4f26daf90c26d744e073eb60a3ebec77ebc9`, as do both local copies.
- **Source-integrity gate extended:** `SOURCE-MANIFEST.json` now pins both legacy audits and `scripts/validate_architecture_sources.py` validates their bytes in addition to the eight canonical statement/audit pairs and raytrace asset. Commits: `c4fc7f11` manifest, `44937f6a` validator. This is committed code, not yet proven by running the script in a checkout.
- **Direct structure evidence:** Fetched all eight Architecture READMEs from GitHub feature branch and confirmed one separated reconstruction guide per file and the four mandatory headings present in all eight. This does **not** certify all local Markdown links or the Python scripts' exit codes.
- **External asset evidence:** `https://assets.01-edu.org/filler/` lists `filler.zip` at 10 MiB, but the ZIP itself could not be retrieved by the browser, so content and game engine remain unverified. Historical TechTarget UDP reference redirects to a new `techtarget.com/news/...` page. Preserved source links must not be silently rewritten. See `02-Architecture-Rust/VALIDATION.md` updated in commit `501d640`.
- **CI visibility:** GitHub connector commit-status and PR-associated workflow-run queries returned empty arrays; **no CI green status** established. Local container cannot clone the private repository without network/auth. The CI YAML contains both the Architecture source and structural gates plus offline resource inventory; inspect Actions from GitHub with appropriate permissions and run in a checkout to confirm.
- **Remaining:** run all local Python gates and full Architecture link audit; verify the Filler ZIP bytes, external asset licensing and historical link redirects; settle Galaxy `road_intersection` placement and the unverified planning count 20. Next track to implement after Architecture acceptance remains **03 Full Stack (JavaScript)**, unless the user reprioritizes.
- **Next action:** Re-run source integrity/structural checks in a full checkout, address any actual failures, and update this handoff with exact CI run link/commit. Keep `master` untouched.

### 2026-11-05 — Architecture validator regression suite and prerequisite matrix

- **Branch:** `feat/piscine-progressive-quests`. Work remains confined to the curriculum and validation tooling; `master` not merged.
- **Implementation:** Added `scripts/test_architecture_validators.py` to regression-test the existing eight-subject structural and external-link tools against temporary synthetic fixtures. **Nine scenarios** cover clean roster, missing editorial link, preserved historical-link warning, absent image, missing section, ignored code fence, duplicate boundary, URL deduplication and parenthesized URL parsing. CI now invokes `python3 -m unittest scripts.test_architecture_validators -v`.
- **Placement evidence:** Added `curriculum/02-Architecture-Rust/PREREQUISITES.md` (evidence-tiered table for eight subjects). Updated Architecture `INDEX.md`, `QUESTS.md`, and `scripts/validate_architecture_structure.py` so learners can inspect source-explicit versus technical/recommended relationships and CI checks the new local links. Updated temporary-test fixture to include `PREREQUISITES.md`.
- **Commits:** `2d1c430` test suite, `7759be3` patch-cleanup fix, `22c2d74` diagnostic assertion fix, `f52270e` CI regression integration; `91e974e` prerequisite matrix, `2fb4b09` structure gate, `a50f718` INDEX, `2cdcf3e` QUESTS, `50cefba` fixture update, `03813ec` validation report.
- **Source observations:** The official 01edu releases include changes to Rust Piscine quests and a `road_intersection` wording update (release history, see https://github.com/01-edu/public/releases). No authoritative named Galaxy node placement yet confirmed. Continue to label the six Architecture quests editorial and the planning figure 20 unverified.
- **Validation boundary:** Repository file updates were confirmed by GitHub connector. Regression suite *has been written and enabled in CI*, but no executed green test result or complete CI run has been confirmed. Private repository checkout unavailable from the current isolated container; do not claim the tests have passed. Historical README and official audit bytes were not modified in this batch.
- **Remaining next:** Inspect current feature-branch Actions run and any failures, execute offline source/structure/test/inventory gates in a complete checkout, then complete HTTP URL audit and Filler ZIP verification; resolve specific `road_intersection` Galaxy placement and compare 20-count planning claim with authoritative list. Update this AGENT after the next batch. Only then consider signing off Architecture and moving to 03 Full Stack (JavaScript).

### 2026-11-05 — Architecture regression execution, static URL counts and CI trigger fix

- **Branch/repo:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`. Keep `master` unchanged.
- **Implemented:** New `scripts/test_architecture_sources.py` (commit `68fe719`) covers 8 synthetic hash-integrity cases, including original instruction, canonical/legacy audits, missing inputs, permitted editorial additions and image integrity. Wired test suite into `.github/workflows/validate-curriculum.yml` (commit `fa0b6fe`). Existing `scripts/test_architecture_validators.py` has nine structural/resource regression cases.
- **Actual isolated test evidence:** Locally reconstituted both Python regression tools and their synthetic fixtures and ran `python3 -m unittest scripts.test_architecture_validators scripts.test_architecture_sources -v`. **17 tests passed, 0 failures.** This confirms reproduced validator behavior only; it is **not a green GitHub Actions run or an execution from an authenticated full private-repository checkout**. Do not report Architecture production CI as certified.
- **Exact live-source inventory (static only):** Directly read all eight current Architecture README texts through connected GitHub and counted **55 unique external URLs**: **26 original-source occurrences**, **30 editorial-resource occurrences**, **1 shared** across those categories. This is not an HTTP availability result; prioritize the documented opt-in checker for network validation.
- **CI trigger gap closed:** Workflow pull-request paths now include `scripts/**` and `tools/**` in addition to curriculum files and workflow YAML, ensuring future validator/test-only PRs trigger CI. Commit `5a69b33`. Architecture evidence refreshed in `02-Architecture-Rust/VALIDATION.md` commit `1d24792`.
- **Unchanged source files:** Original Architecture statements, pinned canonical and legacy audits, Filler Docker pointer, and original raytrace asset remain unmodified. The Architecture count remains 8 verified subject specifications; 20 is still a planning number.
- **Next priority:** Confirm a successful end-to-end Actions run on this feature branch; run the full link checker and record per-URL redirects/errors; verify official Filler ZIP bytes if accessible; establish `road_intersection` Galaxy location and named 20-subject catalog if available. Then move to 03 Full Stack (JavaScript) once Architecture acceptance is complete. Keep updating this AGENT.md for each batch.

### 2026-11-05 — Started 03 Full Stack (JavaScript) source-preserving reconstruction

- **Working repository/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`; preserve `master`. The user's direct request explicitly moved to `curriculum/03-Full-Stack-JS/INDEX.md` after the Architecture batch; outstanding Architecture network/CI and historical Galaxy checks remain tracked in `02-Architecture-Rust/VALIDATION.md`, not silently marked complete.
- **Inventory:** Six parent projects (`make-your-game`, `real-time-forum`, `graphql`, `social-network`, `mini-framework`, `bomberman-dom`) and five extensions (`make-your-game/different-maps`, `history`, `score-handling`, `real-time-forum/typing-in-progress`, `social-network/cross-platform-appimage`), totaling **11 verified existing subject README/audit pairs**. The earlier planning count **29** remains unverified without a named official Galaxy listing.
- **Source comparison:** Retrieved eleven upstream `01-edu/public@master/subjects/<name>/README.md` paths and eleven canonical `audit/README.md` paths; corresponding local audits have **11/11 exact official Git blob SHAs**. Remote text comparison confirms source-exact originals for the two enriched READMEs. `make-your-game/resources/59fps.jpeg` is byte-SHA-identical to upstream blob `345606144d96b3aad18de0c5b6c99b4c526eaf1d`. Source and audit hashes for all eleven subjects are now pinned in `03-Full-Stack-JS/SOURCE-MANIFEST.json`.
- **Progressive catalog:** Created `03-Full-Stack-JS/QUESTS.md` with six editorial quests: GraphQL data/UI → vanilla DOM game and three optional sibling extensions → Real-Time Forum/typing → Social Network/Electron → Mini Framework → Bomberman DOM. It is a learning recommendation rather than a verified official Galaxy unlock graph. `INDEX.md` now links `QUESTS.md`, `VALIDATION.md` and source manifest.
- **First editorial subjects:** Enriched `graphql/README.md` (platform `((DOMAIN))` placeholder, Basic-to-JWT auth, nested/normal/argument GraphQL, 3 information + 1 charts sections, at least 2 SVG graphs, hosting, audit tests) and `make-your-game/README.md` (plain DOM/JS, 60 FPS objective, no Canvas or frameworks, keyboard repeat, lives/score/timer, pause/resume, profiling). **2/11 enriched; 9 remain.** Historical originals and peer audits remain intact; one editorial GraphQL cross-track path was corrected.
- **Mixed-language caveats:** `make-your-game/score-handling` expressly requires a **Go standard-library-only JSON API**; `real-time-forum` uses Go/SQLite/WebSockets plus vanilla JS; Social Network includes Go backend, SQLite, database migrations and containers. `bomberman-dom` explicitly requires the learner-created `mini-framework` and prohibits Canvas/WebGL.
- **Validation code:** Added `scripts/validate_full_stack_sources.py` for eleven Git blob SHA statement-prefix/audit comparisons and the original game image; `scripts/validate_full_stack_structure.py` for eleven project/audit folders, source-versus-editorial links, section completeness and index/navigation. Missing guides are **warnings during this first batch**; final acceptance must make enrichment strict once all subjects are complete. Added both to `.github/workflows/validate-curriculum.yml` but no post-batch Actions run has been certified.
- **Commits:** `8f5b47a` quests, `77eb5a8` GraphQL, `dd09359` DOM game, `5a75892` official manifest, `36ab3bd` source validator, `41f8ca8` structure validator, `0088514` corrected GraphQL local link, `97d4841` validation log, `fe65734` index, `097563c` CI integration. This AGENT update adds another commit.
- **Next concrete implementation:** Audit and enrich all three Make Your Game extensions individually against their own audits, then Real-Time Forum and Typing; continue Social Network, Electron, Mini Framework and Bomberman DOM. Check original assets and local links, run newly wired CI, deepen source equivalence/prerequisite review, and reconcile the historical 29 planning count using actual Galaxy names. Update this AGENT at the end of each batch.

### 2026-11-05 — Full Stack JS: three Make Your Game extensions completed

- **Repository/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`. Keep `master` unchanged. Continue from the source-based eleven-subject, six-quest Full Stack inventory in `03-Full-Stack-JS/QUESTS.md`, not the unverified planning count 29.
- **Implemented and committed:** `make-your-game/different-maps/README.md` (`1677ac5`); `make-your-game/history/README.md` (`206efec`); `make-your-game/score-handling/README.md` (`00bb2e3`). Each now has a separately marked guide with **Prerequisites**, **Skills, Tech Stack & Concepts**, **Suggested implementation milestones**, **Independent test matrix**, **Source and dependency caveats**, and **Learning Resources**.
- **Source/audit verification:** Fetched the official `01-edu/public@master` statement for each extension and compared with the current feature-branch README prefix. **All three match exactly**. Original canonical audit READMEs retained unchanged; official blob SHAs are in `03-Full-Stack-JS/SOURCE-MANIFEST.json`. Guide-specific headings verified in all three. Track now has **5 of 11** subjects enriched; **6 remaining**: `real-time-forum`, `real-time-forum/typing-in-progress`, `social-network`, `social-network/cross-platform-appimage`, `mini-framework`, `bomberman-dom`.
- **Audit-derived content:** Different Maps covers >=3 maps, author-created tile generation, grouped sprite sheet, no Canvas/framework and browser FPS/paint tests; History covers intro → score waypoint → conclusion on win or loss plus reset/performance; Score Handling covers POST/GET **Go** JSON API, descending ranks, five entries/page, name/score/time, submitted percentile, state/invalid-input tests and standard library imports.
- **Discrepancies preserved, not silently fixed:** Different Maps source example has `5 × 5` dimensions but **30 values**; arrow-based `this` lookup is semantically unreliable. Score Handling source explicitly says **Go standard packages only**, whereas the audit mentions **standard packages and Gorilla**—prefer stricter subject contract pending official clarification. Sample JSON `....` is not syntactically valid and percentile example is not a formal formula. See `03-Full-Stack-JS/VALIDATION.md` batch evidence (commit `6a85592`).
- **Validation boundary:** Original text/heading checks performed directly against GitHub, not a complete local runtime execution or green GitHub Actions result. No game implementations, FPS benchmark, Go API integration or full external URL verification has been performed. Previously committed source/structure checkers remain wired to CI, but their current Actions status must be verified separately.
- **Next specific action:** Audit and enrich `real-time-forum` and nested `typing-in-progress` from their official statement/audit pairs; distinguish a source-explicit link to the earlier Go Forum project from a broken historical relocated relative link. Then Social Network, Electron, Mini Framework and Bomberman DOM. After all 11 guides are enriched, make section coverage a strict gate, run CI, verify external resources/assets and reconcile Galaxy placement. Update this AGENT again after each batch.

### 2026-11-05 — Full Stack JS: Real-Time Forum and Typing in Progress enriched

- **Branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`. Preserve original 01edu files and all audits; do not merge to `master`.
- **Implementation:** Enriched `curriculum/03-Full-Stack-JS/real-time-forum/README.md` (commit `963e6ff`) and `real-time-forum/typing-in-progress/README.md` (commit `de5e092`) with separately marked **Reconstruction learning guide** appendices. Each includes six required sections: prerequisites; skills/stack/concepts; milestones; independent test matrix; source/dependency caveats; learning resources.
- **Original fidelity:** Read both upstream `01-edu/public@master` README instructions through connected GitHub, then compared each to the original prefix of its newly enriched README: **2/2 exact matches**. One guide boundary and all six headings verified for both files. Original canonical audit READMEs were inspected and not edited; source/peer-audit blob SHAs pinned in `03-Full-Stack-JS/SOURCE-MANIFEST.json`.
- **Real-Time Forum technical contract:** Go backend + SQLite + Gorilla WebSockets + HTML/CSS + vanilla JS **one-HTML-file SPA** (no frontend frameworks); full seven-field registration, nickname/email login, logout from each view, category posts/comments, online/offline user sidebar, recent-chat sorting and alphabetical ordering for never-messaged users, authenticated private messages with sender name/date, ten most recent messages then ten more per throttled upward scroll. Cross-track original `../forum/README.md#Communication` now points to a missing location; a working editorial reference to `curriculum/01-Imperative-Go/forum/README.md` and its audit was added without changing the original.
- **Typing extension technical contract:** Uses the two-user real-time messaging infrastructure, shows the sender's username in a smooth, readable WebSocket-driven typing indicator, clears on inactivity/stop/conversation end (short delay optional), and works bidirectionally. Editorial tests include privacy, disconnects, throttled start/stop events and no JS frameworks. Avoid treating typing events as required persisted messages.
- **Scope:** Full Stack now **7/11 READMEs enriched**; remaining **four** are `social-network`, `social-network/cross-platform-appimage`, `mini-framework`, and `bomberman-dom`. Original source folder count 11; the old planning count 29 remains unverified. Detailed findings in `03-Full-Stack-JS/VALIDATION.md` commit `4eae460`.
- **Validation boundary:** Two upstream prefix matches and section presence verified directly, but **no end-to-end GitHub Actions run, running Go/WebSocket forum, live browser exercise assessment, or external-link coverage is certified**. The structural and source-hash scripts are committed to CI; inspect actual workflow result before final sign-off.
- **Next implementation:** Enrich Social Network and its cross-platform Electron messenger extension from complete official statements and peer audits. Follow with Mini Framework and Bomberman DOM. Then make guide coverage strict for 11/11 and run source, asset, local-link and external-resource verification. Update this handoff after each batch.

### 2026-11-05 — Full Stack JS: Social Network and Cross-Platform AppImage complete

- **Repository/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`; preserve `master`.
- **Implemented:** Source-preserving individual Reconstruction learning guide appendices for `03-Full-Stack-JS/social-network/README.md` (commit `63dc981`) and its optional `social-network/cross-platform-appimage/README.md` (commit `888e996`). Each includes prerequisites, skills and tech stack, milestones, independent tests, source caveats and learning resources.
- **Original fidelity:** Fetched official upstream `01-edu/public@master` README statements for both and verified current branch README prefixes were exact matches. One editorial guide marker and all six required guide headings verified in both. Existing original canonical audits remain intact and source-pinned in `03-Full-Stack-JS/SOURCE-MANIFEST.json`. Validation findings committed to `03-Full-Stack-JS/VALIDATION.md` as `4b267fb`.
- **Social Network contract distinctions:** Unlike Real-Time Forum's ban, **Social Network requires a JavaScript frontend framework**; Go+SQLite backend, schema migrations, session cookies, JPEG/PNG/GIF uploads, two separate frontend/backend Docker images, follower requests and private/public profile visibility, three post privacy tiers, group invites/join/RSVP events, emoji chats and notifications all remain part of the original. The guide supplies precise browser/API privacy, migration, WebSocket and container test cases. Its one-direction-follow chat eligibility wording and instant-delivery conditions need distinct audit interpretation.
- **Electron optional extension:** Desktop app must use the mandatory Social Network service, not a disconnected demonstration. Requires email/password login and website signup redirect, persistent unexpired session, website-to-desktop WebSocket chat/online state, emoji, cached offline read-only conversations, immediate search-as-you-type, and Windows/Linux/macOS packaging. Canonical audit calls for Windows/macOS VM checks; not executed.
- **Progress:** **9/11 Full Stack subject guides enriched**, remaining **2**: `mini-framework` and `bomberman-dom`. Historical 29 planning number remains unverified. Do not claim executable Go app, Docker deployment, Electron package or green CI from these guide commits.
- **Next concrete implementation:** Enrich Mini Framework from original requirements/audit, then Bomberman DOM (source-explicit dependency on learner-built Mini Framework). Tighten Full Stack validator to require guides for all 11 and add regression cases. Run source/audit hash, local-link, asset and external-resource checks; verify current workflow success before acceptance. Update `curriculum/AGENT.md` again after next batch.

### 2026-11-05 — Full Stack JS: all 11 guides enriched, guide gate made strict

- **Current repo/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`. Do **not** merge into or rewrite `master`.
- **Implemented:** `03-Full-Stack-JS/mini-framework/README.md` editorial enrichment (commit `4b31f6a`) and `03-Full-Stack-JS/bomberman-dom/README.md` editorial enrichment (commit `bc5f5e1`). Both have six mandatory Reconstruction learning guide headings and explicitly audit-based independent tests. All **11/11 source-confirmed Full Stack subject READMEs now enriched** (six parents + five extensions). Original statements and peer audit files untouched.
- **Original source verification:** Fetched upstream 01edu README statements for Mini Framework and Bomberman; each original prefix within feature branch file is an exact text match, with one guide separator and all six required sections. Original Git hashes `e328199` and `28b6f03`; canonical audit Git hashes `4d5c5c2` and `f823573`. Pinned complete 11 subject/audit manifest lives in `03-Full-Stack-JS/SOURCE-MANIFEST.json`.
- **Mini Framework contracts:** Build DOM abstraction, URL routing, state management and custom event handling with **no React/Vue/Angular or similar framework/library**; Markdown API docs; functional TodoMVC whose rendered class/id structure matches the audited reference and supports add/edit/toggle/delete/filter/clear-completed/counter/route URLs. Source discussion of virtual DOM, binding and templating lists **alternatives**, not cumulative required engines.
- **Bomberman contracts:** Must use the learner's own Mini Framework (explicit prerequisite), no Canvas/WebGL/alternative framework, at least 60 FPS objective, WebSocket lobby/chat, 2–4 players, three lives, random destructible blocks, fixed shared map, bombs, three mandatory power-ups. **Original source/audit discrepancy:** Source lobby wording says “more than 2” at the 20-second point but audit tests **two players** after 20 seconds then a 10-second countdown; source and audit preserved, the guide records this tension. Four players trigger 10-second countdown immediately. Bonus features remain optional.
- **Validator/CI improvement:** `scripts/validate_full_stack_structure.py` now hard-fails if any of 11 guides is missing or duplicated (`c7ddb3c`). New `scripts/test_full_stack_validators.py` includes 11 synthetic regression scenarios (`d93fae8`), wired into curriculum Actions workflow (`982b598`). Existing source hash script checks 11 statements, 11 canonical audits and the verified 59fps.jpeg asset. **CI success and actual execution of new tests remain unconfirmed**; do not label green based solely on committed tools.
- **Full Stack validation log:** `03-Full-Stack-JS/VALIDATION.md` commit `5cb8fb7` documents 11/11 coverage, exact official statement matches for final two, difference between base requirements and peer audits and remaining acceptance work.
- **Remaining next work:** Run/inspect GitHub Actions and source/structure regression gates from full checkout; audit all source assets, editorial/historical local links and external URLs; perform final semantic comparison and prerequisite/Galaxy ordering review; reconcile historical planning count **29** with named official Galaxy entries. The current directory has **11 verified existing subject specifications**. Only after these quality gates should the track be marked accepted and subsequent paths begun.

### 2026-11-05 — Full Stack acceptance review: all source prefixes verified; exact-roster and resource gates hardened

- **Working repository/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`. Keep `master` unchanged and continue preserving every original README instruction and original audit.
- **Direct GitHub comparison (current batch):** Fetched **all 11** feature-branch Full Stack READMEs and their **11** official `01-edu/public@master` original READMEs, then compared each feature-branch prefix prior to the editorial marker with the official text. **11/11 exact original matches, 11/11 exactly one guide marker, 11/11 all six required guide headings.** This is verified repository content, not a successful CI run or a student code assessment.
- **Cross-track link/source check:** Fetched and confirmed actual existence of `curriculum/01-Imperative-Go/INDEX.md`, `curriculum/01-Imperative-Go/forum/audit/README.md`, `curriculum/01-Imperative-Go/good-practices/README.md`, and the original `curriculum/03-Full-Stack-JS/make-your-game/resources/59fps.jpeg` with official blob SHA `345606144d96b3aad18de0c5b6c99b4c526eaf1d`. Historic source links to `../forum` or `../good-practices` remain intentionally untouched; reconstructed editorial links use working target paths.
- **Manifest protection improved:** `scripts/validate_full_stack_sources.py` now requires the **exact named 11 subjects**, not just len=11 (commit `fdbfb12`); `scripts/validate_full_stack_structure.py` independently enforces that roster (commit `6723dbd`). Added synthetic regression for replacement of a real subject with an invented name while retaining the count (commit `43238db`).
- **Resource verification tooling:** Added `scripts/audit_full_stack_links.py` (commit `bdcbda4`) for offline source/editorial external URL inventory and opt-in network checking; added offline inventory to `.github/workflows/validate-curriculum.yml` (commit `c24f0fe`). No claim of complete live HTTP coverage.
- **Documentation correction:** Updated `03-Full-Stack-JS/QUESTS.md` status checklist (commit `693eef1`), `03-Full-Stack-JS/VALIDATION.md` current acceptance and roster evidence (commit `6e86d4a`), then fresh 11/11 direct source-equality findings (commit `9725391`). The older dated logs remain for historic handoff but the current status is **all eleven guides enriched and exact source checked**.
- **GitHub Actions outcome:** Status and commit-linked workflow-run queries for commit `6e86d4a` returned **empty arrays**, which **does not** establish a green workflow. An actual run or full authenticated checkout must be inspected for CI acceptance; scripts/regression tests have been committed but an end-to-end run on this exact revision is not certified.
- **Remaining high-priority work:** Real-check the source, structure, regression and URL-inventory Python scripts; audit every source asset and external resource, including redirects/licensing and historic local link warnings; perform exercise-by-exercise semantic comparison and authoritative Galaxy placement review. The old planning count **29** remains unverified versus **11 named actual project folders**. Do not mark Full Stack fully accepted on the basis of README enrichment alone.
- **Exact next terminal commands** (repo root): `python3 -m unittest scripts.test_full_stack_validators -v`; `python3 scripts/validate_full_stack_sources.py`; `python3 scripts/validate_full_stack_structure.py`; `python3 scripts/audit_full_stack_links.py`. For live URLs: `python3 scripts/audit_full_stack_links.py --check --output full-stack-links.json`. Update AGENT after the next batch, without merging into master.

### 2026-11-05 — Full Stack: actual CI failure repaired and successful runner verified; prerequisites audited

- **Repository/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`; `master` remains untouched.
- **New GitHub Actions evidence:** Used the connected repository's Actions **run collection** endpoint and inspected run job steps and raw logs (previous commit-status and PR-only workflow wrappers yielded empty arrays and were misleading). [Run 41975297922](https://github.com/Vict1111-code/learning-platform/actions/runs/41975297922) was **failed**: all earlier source/structure/test gates passed, but the new external URL-auditor crashed with `FileNotFoundError` referencing `curriculum/02-Full Stack-Rust/` instead of `03-Full-Stack-JS/`. Fixed `scripts/audit_full_stack_links.py` `BASE` and report `track` (commit `f72fbfb`).
- **Successful actual CI:** [Run 41975397530](https://github.com/Vict1111-code/learning-platform/actions/runs/41975397530) on commit `f72fbfb66866d33af5f7df6dc54feec416c48f14` **completed successfully**, including Go, Architecture, Full Stack and Piscine gates. Runner logs: Full Stack source **11 statements/11 audits/1 asset, 0 errors**; structure **11 subjects, 0 errors, 12 preserved historical relative-link warnings**; full-stack synthetic regressions **12 tests passed**; external URL inventory **109 unique references**; Piscines strict validation **0 broken local links and 0 warnings**. Note that newer commits need their own CI success confirmation.
- **New regression:** `scripts/test_full_stack_validators.py` now checks that the auditor's **real, unpatched** configured source root is `curriculum/03-Full-Stack-JS`, and still tests URL inventory against synthetic fixtures (commit `528a2e1`). This catches path-copying defects that synthetic BASE patches alone would hide.
- **Prerequisite audit:** Added `03-Full-Stack-JS/PREREQUISITES.md` (commit `f940eef`) documenting all **11 source-confirmed** project paths with evidence tiers: explicit extensions, previous Go Forum experience, Social Network JS-framework usage before Mini Framework, Bomberman **required** Mini Framework, recommended game/Go skills. Keeps optional Different Maps/History/Score Handling, Typing and Electron distinct from mandatory parent contracts. No fabricated official Galaxy unlock metadata. Linked matrix in the `INDEX.md` and `QUESTS.md` (commits `64f6a54`, `36df370`); source/structure checker and fixture include its local links (commits `c620386`, `1991383`).
- **Static external URL verification:** All 11 current Full Stack README texts yielded **109 distinct URLs** (76 appearing in historical source, 39 editorial, 6 shared; 70 historical-only, 33 editorial-only). Offline inventory now runs green. **Live HTTP checks, redirects and rights to external assets have NOT been certified.**
- **Documentation:** `03-Full-Stack-JS/VALIDATION.md` updated with dated verified CI/traceback information and current pass conditions (commit `bc5f24c`). Do not confuse commit of a guide with completion of its corresponding learner implementation.
- **Remaining next:** Confirm current head run after `528a2e1` and later documentation updates. Run bounded external URL checker with `--check`, classify old/redirected resources, review official Galaxy node count 29 and real unlock ordering; preserve original statements and audits. Final sign-off is possible only after these acceptance gaps are resolved. Keep AGENT updated after each batch; never merge to `master` without user instruction.

### 2026-11-05 — Full Stack live external resource validation completed (107 URLs)

- **Repository/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`; keep `master` untouched, preserve original upstream instructions and peer audits.
- **Latest verified successful baseline:** [Curriculum run 41976179248](https://github.com/Vict1111-code/learning-platform/actions/runs/41976179248) on `ee93c2c1` passed all strict steps, including source hashes, structure, synthetic regressions and Piscines. The dedicated network-enabled [Full Stack live URL run 41976179112](https://github.com/Vict1111-code/learning-platform/actions/runs/41976179112) passed as well, and saved `full-stack-links.json` as the `full-stack-url-audit` artifact.
- **Actual live URL results:** **107 unique normalized references** after link extraction fixes: **102 reachable**, **3 `((DOMAIN))` campus GraphQL placeholders** correctly not probed, and **2 HTTP 403** access-restricted historic Medium articles; **no other HTTP errors or request failures** in that run. A 403 alone does not establish a dead link. Machine-readable artifact and detailed log are on run 41976179112.
- **Fixes from first live audit:** First run `41976012274` had two 404s among four HTTP errors: one genuinely outdated **editorial** OWASP JWT cheat sheet URL in `graphql/README.md`, replaced with OWASP Authentication Cheat Sheet (commit `0d97294`), and one false URL from an original Markdown `[Transform](url)/` link whose closing `)/` was included in URL extraction. Fixed auditor normalization (commit `83f3e80`) plus regression check (commit `ee93c2c`). Original instruction prefix and peer audits preserved verbatim.
- **Workflow:** Added `.github/workflows/audit-full-stack-resources.yml` (commit `b8e9890`) to run external HTTP checks on feature-branch changes and workflow dispatch; network failures are informational rather than breaking curriculum source integrity. JSON report artifact retained 30 days. Added campus-host-placeholder skip (commit `119011f`) and tests (commit `cc1ca44`); corrected OWASP and Markdown parse issues. **Important:** This is one-time actual verification on a network runner; URLs can change.
- **Documentation:** `curriculum/03-Full-Stack-JS/VALIDATION.md` now records original/fixed URLs, all runs, counts, source-only 403 classification and acceptance boundaries (commit `f3abe60`). The current **107 URL** count supersedes earlier 109 and 108 snapshot counts.
- **Remaining work before final Full Stack acceptance:** Cross-check named official Galaxy nodes and the old planned figure **29** against the **11 actual verified local project specifications**, confirm exact unlock sequence (the six quest groups are still editorial), review live-link target relevance/content rights and any source-to-audit semantic discrepancies. Do not create imaginary missing tasks or replace historical instruction text. Future CI runs on later documentation commits should be checked independently. Next user “Next” can begin authoritative Galaxy research or broader curriculum track while keeping this open issue explicit.

### 2026-11-05 — Began 04 Algorithm: verified and enriched four original subjects

- **Repository/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`; never merge to `master` or alter original peer audits unless explicitly authorized. The user chose to proceed to `curriculum/04-Algorithm/` after Full Stack. Its historical Galaxy count **nine** is **not** the verified current filesystem count.
- **Inventory/source provenance:** Four actual original source-plus-audit pairs: `math-skills`, `linear-stats`, `guess-it-1`, `guess-it-2`. Compared all eight original Git blob SHAs with `01-edu/public@master/subjects/<name>/README.md` and `audit/README.md`: **8/8 match**. After enrichment fetched all four amended READMEs plus official originals and compared pre-separator source prefixes: **4/4 exact matches**, one editorial boundary and six guide sections per subject. SHA manifest `04-Algorithm/SOURCE-MANIFEST.json` commit `c83ecc2`.
- **Implemented editorial guides (4/4):** `math-skills/README.md` `0c076f0`; `linear-stats/README.md` `cd8da73`; `guess-it-1/README.md` `d9f36f7`; `guess-it-2/README.md` `80bebfe`. Each appended clearly separated Reconstruction learning guide with prerequisites, skills, milestones, independent test matrix, source caveats and learning resources. Original instructions and audits remain byte-identical.
- **Pedagogy/source contract:** Math Skills computes mean/median/population variance/SD from a file with **rounded integer** results; Linear Stats reads y-values where x is zero-based line number and prints regression at **six decimals** and Pearson coefficient at **ten**. Guess It 1 explicitly builds on Math Skills, predicts next-value intervals, requires executable `student/script.sh`, and competes on **Data 1–3** against big-range/average/median (three runs each, >=2 wins); Guess It 2 explicitly builds on Linear Stats with **Data 4–5** and big-range/linear-regr/correlation-coef opponents. `nic` and `mse` are bonus where specified. Stats tasks allow any language; prediction tasks restrict to Go, JS, Rust or Python.
- **Progressive navigation:** `04-Algorithm/QUESTS.md` commit `cee3fe2`, `PREREQUISITES.md` `a2aba33`, `VALIDATION.md` `5d2e3a7` (subsequently updated), and `INDEX.md` `c251b0e`. Suggested linear order Math Skills → Linear Stats → Guess It 1 → Guess It 2; graph allows branching after Math Skills. Differentiate editorial sequence from official Galaxy unlock ordering.
- **Validation/CI:** `scripts/validate_algorithm.py` `1bc2b78` asserts exact four-name roster and Git original README/audit hashes, all guide sections and navigation/local link integrity. `scripts/test_algorithm_validators.py` `092db43` adds nine fixture scenarios; both are wired into `.github/workflows/validate-curriculum.yml` at commits `751b1f1` and `da7cf91`. Actual first Algorithm-structure CI run `41977048945` **passed**; final regression-inclusive run `41977116468` was in progress at first inspection, check latest status.
- **Unresolved external assets:** Original audit references two separate ZIP testers: `https://assets.01-edu.org/stats-projects/stat-bin-dockerized.zip` for Math Skills/Linear Stats and `https://assets.01-edu.org/guess-it/guess-it-dockerized.zip` for both Guess Its. Browser text fetch cannot inspect ZIP contents; their archive validity, tester behavior and safe execution have not been established. No project solutions, compiled binaries or score results are claimed.
- **Next specific work:** Confirm regression CI outcome, run initial external-resource URL/binary file checks with reproducible status evidence, verify nuanced mathematical scoring and edge cases without rewriting originals, reconcile the historical nine planning count against named Galaxy nodes, review any missing project discovery. Keep `04-Algorithm/VALIDATION.md` and this `curriculum/AGENT.md` updated after each batch. Full Stack's Galaxy placement count 29 remains independently unresolved and should not block working on the explicitly selected Algorithm track.

### 2026-11-05 — 04 Algorithm: official tester archives and all external URLs verified

- **Repo/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`. Continue preserving canonical original instructions and peer audits, edit only separately marked educational supplements/track documentation and code validators. Keep `master` unchanged; user advances with “Next”.
- **Current Algorithm inventory:** Four **verified** subjects, each source/audit hash-protected and enriched: `math-skills`, `linear-stats`, `guess-it-1`, `guess-it-2`. Initial plan count **nine** not yet reconciled to Galaxy source names. All four guides and `SOURCE-MANIFEST.json` were completed in previous batch; look in `04-Algorithm/VALIDATION.md`, `QUESTS.md`, `PREREQUISITES.md` and `INDEX.md`.
- **Implemented in this batch:** New `scripts/audit_algorithm_resources.py` (commit `8879016`, bounded ZIP inspection refinement `5f95d73`), `scripts/test_algorithm_resources.py` six unit tests (`20a71a1`), offline CI integration (`ae5596e`) and dedicated network-enabled `.github/workflows/audit-algorithm-resources.yml` (`605a080`). Live audit checks external URLs via bounded HEAD/GET; can download official ZIPs up to 40 MiB, validate CRC/central directory, flag unsafe paths/symlinks and record metadata, **without extracting or executing** tester code; 200 MiB expanded/10,000 entries cap avoids decompressing archive bombs.
- **Actual external checks:** [Live audit 41978090211](https://github.com/Vict1111-code/learning-platform/actions/runs/41978090211) **succeeded**. Algorithm source, audits and editorial sections together have **12 distinct external URLs, all 12 reachable**. Both official ZIP archives downloaded as valid ZIPs with no flagged unsafe paths/symlinks. Stats reference archive: **2,265,728 bytes**, SHA-256 `2b0c6191422a42b958afeb39188c0fd14c2242d3cde170d42798566d17768c90`, 7 entries including math-skills and linear-stats executables. Guess It tester: **9,704,358 bytes**, SHA-256 `fb4225bea8f1923e83149bd17f6fcd4eb6063081949d00f196d3389671aa85d0`, 75 entries, README and many datasets. See committed `04-Algorithm/TESTER-MANIFEST.json` (`b765285`) for SHA/provenance, and updated `04-Algorithm/VALIDATION.md` (`3cba4d7`) / INDEX (`c0440ad`). Workflow artifact `algorithm-resource-audit` retains machine-readable detailed report for 30 days.
- **CI regression fixed:** Early curriculum runs `41978062482` and `41978090057` failed because the new test mistakenly expected nonexistent `audit.ROOT`. Fixed fixture assertion to use captured actual `audit.BASE` (commit `c70b4fe`). Both [curriculum validation 41978158089](https://github.com/Vict1111-code/learning-platform/actions/runs/41978158089) and [Algorithm live audit 41978158178](https://github.com/Vict1111-code/learning-platform/actions/runs/41978158178) **passed** after that correction; earlier Algorithm 9 source-integrity fixture tests also passed. Future changes need fresh run confirmation.
- **Source integrity boundary:** Original 01edu README prefixes 4/4 exact, original audit blobs 4/4 match, and individualized educational guides all four present with six sections. Neither original student solution nor tester binary code has been run; ZIP integrity doesn't establish security of execution or correctness of program outputs. External HTTP status changes over time.
- **Remaining next work:** Review actual original tester README/documentation and dataset structure in ZIPs when safely accessible (no binary execution needed); reconcile 9 planned Algorithm nodes with named official Galaxy graph entries, and evaluate math/population rounding, regression formatting, scorer protocols against the official docs. Update `04-Algorithm/VALIDATION.md` and this AGENT after the next implemented batch. Do not fabricate extra tasks or move original folders without official proof.

### 2026-11-05 — Began 05 AdminSys, source-authenticated six-project curriculum

- **Repository/branch:** `Vict1111-code/learning-platform@feat/piscine-progressive-quests`. User explicitly selected `05-AdminSys` after Algorithm. Do not merge into `master`, modify canonical 01edu instructions/audits or claim runnable lab implementation.
- **Original inventory:** `linux`, `login`, `add-vm`, `connect`, `remote`, `scan`: **six actual** project directories with `README.md` and canonical `audit/README.md`. The historical **17** planning count is **not confirmed** against official Galaxy nodes—do not fabricate eleven extra projects. All **12 original README/audit blob SHAs match** `01-edu/public@master`. Also compared **four local images** (`linux/tux.png`, `login/tron.jpg`, `scan/scan1.png`, `scan/scan2.png`) with official upstream directory listing Git SHAs: **4/4 match**. Source hashes are pinned in `05-AdminSys/SOURCE-MANIFEST.json` (commit `2714e28`).
- **Enrichment complete:** Six individualized, separately marked `## Reconstruction learning guide` appendices: Linux `aa6cb91`, Login `ce91d9c`, Add VM `9bb0518`, Connect `e8c571e`, Remote `dac4d04`, Scan `531d0fa`. Each has prerequisites, skills/tech stack, implementation milestones, independent audit test matrix, source/dependency caveats and resources. Fetched all six amended READMEs and official originals; **6/6 exact original instruction text prefixes**, six single editorial separators and all six guide sections. Original audits/subject statements were not edited.
- **Learning order and evidence:** `05-AdminSys/QUESTS.md` `a3f3e31`, `PREREQUISITES.md` `42d7bf7`, updated `INDEX.md` `acaa954`, `VALIDATION.md` initially `47b7a2a`, subsequently amended for source/CI evidence through `ee4e800`. Editorial quests: Linux + Login (Debian and console basics); Add VM (provided guest/snapshot); Connect + Remote (duplicate IP, DHCP, SSH NAT port-forward and UFW); Scan (two supplied authorized lab VMs). **No claim of official Galaxy unlock order.**
- **Safety/source caveats:** Login's fixed password and course-provided guest's **single-space root password** must stay inside disposable isolated VMs, never production, host or exposed LAN. Connect's duplicate `192.168.0.2` between machine1/machine2 is intentional; only learner-controlled machine2 should be corrected. Remote's SSH port change is not production security hardening. Scan's ARP/IP/TCP discovery is **only** for the supplied `01_scan_laptop` and `01_scan_RRF-CONTROL` lab VMs. Original Linux duplicates the Installation heading; original Login numeric/IP examples are historical; Scan source/audit target prompt capitalization differs.
- **Automated verification:** Added `scripts/validate_adminsys.py` `5ae6029` to enforce exact six roster, 12 original blob SHAs, four original image hashes, exactly one six-section guide per README and no broken editorial/nav links; original historical links are only warnings. Added ten synthetic regressions `scripts/test_adminsys_validators.py` `ca2fe8e`, both wired into `.github/workflows/validate-curriculum.yml` `27befec`. First Actions run `41979217621` showed **both AdminSys-specific steps succeeded**; check overall run conclusion before calling full workflow passed.
- **Next work:** Check latest Actions result; verify **14 external architecture-specific VM archive links** (Add VM 2, Connect 6, Remote 2, Scan 4) without downloading/executing huge untrusted appliances; audit other editorial learning resources and URLs, report mismatch between UTM archive displayed name and actual URL in Add VM. Reconcile historical plan count **17** against named official Galaxy nodes. Continue updating `05-AdminSys/VALIDATION.md` and `curriculum/AGENT.md` after each implementation; keep `master` untouched.

