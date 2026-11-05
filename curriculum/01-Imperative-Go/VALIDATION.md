# Imperative (Go) — Source and Learning Path Validation

**Updated:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Incremental. This report distinguishes historical source integrity, local assets, instructional enrichment and untested behavior.

## Scope

- Current source-tree inventory: six base projects and 17 nested extensions, totaling **23** project subjects.
- Original planning catalog count: **62**; 39 subjects have not yet been reconciled with this path's source tree. No missing projects have been fabricated.
- [QUESTS.md](./QUESTS.md) is a six-quest **editorial navigation overlay** on the existing directories, not official 01edu unlock ordering.

## Completed original-source checks

| Group | Official instructions compared | Official audits compared | Status |
| --- | ---: | ---: | --- |
| Six base projects before enrichment | 6 / 6 | Not exhaustively checked | Exact text matches with `01-edu/public@master` |
| ASCII Art base + five extensions | 6 / 6 | 6 / 6 | All source READMEs and corresponding audit READMEs were exact text matches with `01-edu/public@master/subjects/ascii-art[/extension]/` **before** enrichment |

**Comparison method:** Directly fetched original and reconstruction files and compared their full strings. Editorial material was then appended below a clear `Reconstruction learning guide` heading, preserving the historical content. This does not test learner solutions.

## ASCII Art assets restored and verified

The three original banner text files were absent from this reconstruction. They were restored directly from the official `01-edu/public@master/subjects/ascii-art/` source and their Git blob SHAs were subsequently verified against the reconstructed repository tree.

| File | Exact official Git blob SHA | Restored locally |
| --- | --- | --- |
| `ascii-art/standard.txt` | `77f3ea44e1ef356a71ad2891e68c365923945245` | Yes, SHA identical |
| `ascii-art/shadow.txt` | `d7cdb43a5b2b95e5a8802a71b33fb653716993e1` | Yes, SHA identical |
| `ascii-art/thinkertoy.txt` | `725d71eaf76504f63d6bdf297fb9a70306196a55` | Yes, SHA identical |

All six ASCII Art README paths were fetched after enrichment, and the original audit paths and restored shared `good-practices/README.md` were present.

## Editorial enrichment — Quest 02

The following six projects now have individualized **Skills, Tech Stack & Concepts**, prerequisites, implementation milestones, independent test guidance, and learning resources:

1. `ascii-art`: banner parsing, eight-row ASCII rendering, whitespace and newline correctness.
2. `ascii-art/fs`: banner selection and CLI argument checks.
3. `ascii-art/output`: output-file flag, file errors and output fidelity.
4. `ascii-art/color`: selection, color flags and terminal styling.
5. `ascii-art/justify`: terminal widths, alignment and padding.
6. `ascii-art/reverse`: inverse glyph lookup and decoding validation.

The original `audit/README.md` files were not edited.

## ASCII Art Web and extensions — 2026-11-05

| Subject | Official README | Official public peer audit | Learning guide |
| --- | --- | --- | --- |
| `ascii-art-web` | Exact text match before enrichment | Exact text match | Added |
| `ascii-art-web/stylize` | Exact text match before enrichment | Exact text match | Added |
| `ascii-art-web/export-file` | Exact text match before enrichment | Exact text match | Added |
| `ascii-art-web/dockerize` | Exact text match before enrichment | Exact text match | Added |

All eight original files were compared with their matching `01-edu/public@master/subjects/ascii-art-web[/extension]/` texts using direct full-string equality before changing any subject README. The four original peer audits were not edited.

**Local source links:** In the original four README texts, the eleven relative Markdown references to their parent projects, three restored banners and shared `good-practices` resource all resolve to existing paths in the current repository Git tree. No source-relative link was altered. A directory named `templates/` is not present because the reconstructed material is the assignment specification, **not a submitted Go web application**; the requirement to create project HTML templates is part of the student's implementation task.

**Behavioral contracts confirmed against audits:**

- Base app: GET `/`, POST `/ascii-art`, HTML templates, original banner selection, exact renderer output, correct status codes and permitted Go packages.
- Stylize: CSS, contrast/readability, responsive layout, consistent UI and user feedback.
- Export: downloadable output and required `Content-Type`, `Content-Length` and `Content-Disposition` headers; downloaded data must match displayed output.
- Dockerize: Dockerfile, image and running container, labels/metadata, runtime filesystem including templates/assets, and host-to-container port access.

**Limitations:** This batch validated instructional source integrity, audit integrity and Markdown path existence only. No web server, Docker image, frontend or HTTP integration test was executed. External URL availability has not been exhaustively verified.

**Enrichment progress:** `go-reloaded` (1) + `ascii-art` and extensions (6) + `ascii-art-web` and extensions (4) = **11 of 23** current Imperative project READMEs enriched.

## Groupie Tracker source, audit and API review — 2026-11-05

- Five original subjects (`groupie-tracker`, `visualizations`, `search-bar`, `filters`, `geolocalization`) and their five peer audits were directly compared against corresponding `01-edu/public@master/subjects/groupie-tracker[/extension]/` source files: **10 of 10 full-text matches before enrichment**.
- Five corresponding README files now contain individually tailored learning guides, explicit prerequisite paths, source-driven test cases and primary references. Historical subject text and original peer audits were preserved.
- All relative Markdown links in the five original statements resolved in the current Git tree, including the base project, shared `good-practices`, `searchExample.png` and `filters_example.png` assets.
- **External API remains unverified:** requests to the original `https://groupietrackers.herokuapp.com/api` and its `artists` endpoint were not accessible through the verification tool. The official `01-edu/groupietrackers-api` source documents artists, locations, dates and relation resources, but an equivalent hosted endpoint or executable local dataset has **not** been established. Do not interpret the failed access as definitive permanent downtime or substitute unrelated data.
- Independent audit examples for artists, dates, search suggestions, filters and geocoding require the historical API dataset. Their output correctness cannot currently be certified, and no learner web application was executed.
- **Progress:** 16/23 Imperative Go projects now have enriched learner guides (Go Reloaded 1 + ASCII Art 6 + ASCII Art Web 4 + Groupie Tracker 5). The seven remaining subjects are `lem-in` and `forum` with five forum extensions.

## Lem-in algorithmic project audit — 2026-11-05

- Retrieved `curriculum/01-Imperative-Go/lem-in/README.md`, `audit/README.md` and `examples/README.md`; directly compared all three to `01-edu/public@master/subjects/lem-in/`. **3/3 full-text matches** before editorial enrichment.
- Added a Lem-in reconstruction learning guide with explicit graph-building/validation prerequisites, pathfinding and schedule-planning milestones, independent output/complexity checks and references. Did **not** modify original instructions, original audit or example corpus.
- The sole original relative Markdown link to `../good-practices/README.md` resolves after the shared official reference was restored. The peer audit's `../examples/README.md` link also resolves.
- Original examples `example00`–`example07` and `badexample00`–`badexample01` are **embedded in `examples/README.md`**, not provided as standalone `.txt` files. The learning guide explicitly explains how learners can copy those inputs.
- Recorded audit requirements: valid examples 00–05 have maximum turn thresholds of **6, 8, 11, 6, 6, 8**; invalid examples require `ERROR: invalid data format`; large cases of 100 and 1,000 ants have audit runtime expectations of 1.5 and 2.5 minutes respectively.
- **Limits:** This was a specification/audit/example verification, not an implementation or execution of a Go ant simulation. Scheduling optimality and hardware-specific performance are untested.
- **Progress:** 17 of 23 current Imperative project READMEs have individualized learning guides. Six Forum-related projects remain.

## Forum and five extensions — source/audit verification (2026-11-05)

All six original Forum project statements and six public peer audits were compared against `01-edu/public@master/subjects/forum[/extension]/` using exact full-text equality **before** adding editorial learning guides: **12/12 exact matches**. All original audit files remain unchanged.

| Project | Requirements verified from original statement and audit |
| --- | --- |
| `forum` | SQLite CREATE/INSERT/SELECT, account registration, sessions, posts, comments, reactions, filtering, Docker |
| `forum/authentication` | Both Google and GitHub authentication; account/session integration and errors |
| `forum/image-upload` | PNG/JPEG/GIF support, image persistence, uploads exceeding 20 MB rejected |
| `forum/moderation` | Guest, user, moderator and admin roles; requests, reports, promotions and demotions |
| `forum/advanced-features` | Activity records, notifications for reactions/comments, edit and remove functionality |
| `forum/security` | HTTPS, TLS and timeout configuration, rate limiting, protected passwords, session IDs |

The **12 relative Markdown references in the six original project statements all resolve** to the restored good-practices reference, the parent Forum instructions and the ASCII Art Web Docker extension. Source/audit content was not rewritten. Each README now has an individual `Reconstruction learning guide` with technical concepts, prerequisites, milestones, audit-derived test cases and further reading. Secure password hashing is explicitly identified as a safer modern practice where the historical audit describes password "encryption"; the historical wording is preserved.

**Progress:** All **23/23 currently located Imperative Go project READMEs** have added learning guidance. This is **not** a claim that the older **62-subject** planning catalog is fully imported, nor that every modern URL, peer audit, runtime app, or security implementation was tested.

## Dedicated Imperative Go structural CI (2026-11-05)

- Created `scripts/validate_imperative_go.py` to assert the 23-entry progressive index, prevent duplicate/unlisted project README folders, require per-subject audit files and enriched sections, check relative Markdown links throughout this path and require the three official ASCII banners.
- Added the Imperative validation step to `.github/workflows/validate-curriculum.yml`, alongside the two existing Piscine validators.
- First execution ([run 41962397897](https://github.com/Vict1111-code/learning-platform/actions/runs/41962397897)) **failed with one real editorial naming inconsistency**: `go-reloaded` used `## Learning guide — Quest 01` instead of the standardized `## Reconstruction learning guide`. The heading was normalized in commit `f44343e`, without changing the original task.
- Final CI passing status **must be checked for the new commit** before certifying structural validation.

## Project count reconciliation — 2026-11-05

See [CATALOG-RECONCILIATION.md](./CATALOG-RECONCILIATION.md) for exact inventory and source of the earlier count discrepancy.

- **Verified distinct subjects:** Six parent projects + 17 extensions = **23**, each with a canonical peer audit and editorial learner guide.
- **Historical root repository table:** `6 Projects | 61 Files`; the column's unit is *files*, not exercises.
- **Current directory tree:** 68 files, including three newly restored original ASCII banners and three newly authored/reference files (good-practices, QUESTS.md and VALIDATION.md). Removing those six reconstruction additions yields **62 legacy-category files including INDEX.md**. This near-match to the old 61-file label is not an independently confirmed derivation of the user's 62-subject planning number.
- **Count status:** `62 subjects` remains an unresolved *planning count*, with no authoritative named 62-subject list. **Do not report 39 missing exercises as established fact.**
- **Legacy audit variants:** All 11 `audit.md` files differ from their corresponding canonical `audit/README.md` in Git SHA and direct content comparisons. One materially different image-upload example was identified. They are preserved for separate provenance reconciliation, not silently removed.
- **Remaining:** Full external URL testing; automated original-text/audit preservation checks; assessment semantics and data asset provenance; confirmation of Galaxy placement from an authoritative named mapping.

## Automated original-source and asset preservation gate — 2026-11-05

A pinned [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) now records the Git blob hashes from the complete official `01-edu/public@master` tree `cf255dd85e85da3dfd55aee4873c89b25c14b04c`. It inventories:

- **23 original project README statements**; the validator hashes the complete historical prefix before the separately labeled editorial learning guide.
- **23 canonical peer-audit README files**; each must match its official Git blob byte-for-byte.
- **5 original assets/reference files**: the three ASCII banner TXT files, Lem-in example corpus, and good-practices reference. For good practices, the validator checks the unchanged official prefix separately from the existing editorial provenance appendix.

The offline validator `scripts/validate_imperative_sources.py` computes Git-compatible blob SHA-1 values over actual bytes and compares them with the pinned manifest; it does not need network access and does not allow the original task or audit contracts to drift silently. The curriculum GitHub workflow runs it immediately after the existing 23-project structural check.

- First workflow attempt [41964059141](https://github.com/Vict1111-code/learning-platform/actions/runs/41964059141) found **one** mismatch: checking the entire good-practices file also hashed its disclosed editorial appendix. The other **23 source prefixes, 23 audits and 4 other assets matched**.
- Validator fix `07903299b10e9fbcab5589a11a6b327828bb71ae` restricts that specific check to the original reference prefix; [run 41964161328](https://github.com/Vict1111-code/learning-platform/actions/runs/41964161328) **completed successfully**.
- This makes source preservation continuously enforceable in CI. It does **not** certify the feasibility of learner solutions, semantics of each editorial explanation, historical external URLs, or correctness of the original private Galaxy order.

### Focused external URL checks (not exhaustive)

On 2026-11-05, the official Go `net/http` documentation and Docker's build best-practices page were accessible through the verification browser. The historical `https://groupietrackers.herokuapp.com/api` endpoint was not retrievable. A direct GitHub API lookup for the previously cited `01-edu/groupietrackers-api` repository returned 404 in this verification session, although web-index results still describe its former contents. **Neither historical service has been verified as a working learner dependency.** Do not label either as currently confirmed operational or claim that the source API's data is available to execute its audit tests.

## External-learning-resource audit — 2026-11-05

The editorial URL inventory command `scripts/audit_imperative_links.py` was added to the existing GitHub Actions curriculum workflow. Its first successful run, [41964565829](https://github.com/Vict1111-code/learning-platform/actions/runs/41964565829), identified **60 distinct Markdown HTTP(S) links** across the 23 editorial project learning guides; it prints an inverse URL → project-path list and does **not** request the internet.

Selected official resources (Go, Docker, GitHub OAuth, MDN, Nominatim) were manually opened and verified. The previously recommended GitHub repository `01-edu/groupietrackers-api` returned 404 and was removed as an asserted accessible repository from the Groupie Tracker editorial notes; the original Groupie Tracker source text stays unchanged. The browser Geolocation reference in Groupie Tracker geolocalization was corrected to forward-geocoding documentation and the public Nominatim usage restrictions clarified. The historical Groupie Tracker Heroku API still could not be accessed by the verifier.

See [EXTERNAL-LINK-REVIEW.md](./EXTERNAL-LINK-REVIEW.md) for detailed results and exclusions. **This was a targeted live sample plus a comprehensive editorial Markdown URL inventory, not full verification of all 60 links**.

## Not yet certified

- [ ] Run a dedicated Imperative Go path validator (the current GitHub Actions workflow validates the Piscines).
- [ ] Verify source-local image/example assets and all links across all six parent projects and 17 extensions.
- [ ] Test the three banner fixtures through a sample Go renderer; no learner solution or executable is included here.
- [ ] Validate each external API endpoint; in particular the historical Groupie Tracker Heroku API may be obsolete.
- [ ] Review the actual audits (beyond byte identity), bonus requirements and core project contracts against learning objectives.
- [ ] Confirm whether the unverified 62-subject planning figure has a named authoritative Galaxy list; distinguish it from the old 61-*file* root table. Current evidence proves 23 subject folders only.
- [x] Enrich all 23 currently located Imperative Go subject READMEs. Verify original statements/audits and maintain original tasks.
- [ ] Update `../AGENT.md` after each completed batch.

## Immediate next batch

Investigate the 62-versus-23 subject catalog discrepancy, verify external URL reachability and add dedicated source/audit regression checks.
