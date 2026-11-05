# Full Stack (JavaScript) — Reconstruction validation log

**Updated:** 2026-11-05  
**Working branch:** `feat/piscine-progressive-quests`  
**Status:** All 11 guides enriched. **Full CI passed on commit `f72fbfb` (run 41975397530)**; live external-link verification and official Galaxy ordering remain pending.

## Verified inventory

The present track contains **six parent projects and five nested extensions = eleven subject directories**. All eleven have a learner-facing `README.md` and an `audit/README.md`. The earlier planning figure **29** has not been reconciled to a named source-backed Galaxy list and must not be treated as a confirmed folder count.

| Parent | Additional subjects |
| --- | --- |
| Make Your Game | Different Maps, History, Score Handling |
| Real-Time Forum | Typing in Progress |
| GraphQL | — |
| Social Network | Cross Platform AppImage |
| Mini Framework | — |
| Bomberman DOM | — |

## Original-source comparison

The eleven current README instruction texts were inspected against `01-edu/public@master/subjects/<subject>/README.md`; original audit files were checked against the matching public `audit/README.md` and all eleven audit blob SHAs matched. Source blob hashes have been pinned in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json).

The original `make-your-game/resources/59fps.jpeg` Git blob is present and matches the official asset SHA `345606144d96b3aad18de0c5b6c99b4c526eaf1d`. Other resource directories and external dependencies still require inventory.

**Integrity boundary:** GraphQL and Make Your Game editorial enrichment was appended after the explicit `## Reconstruction learning guide` separator. The original statement and audit blocks were not intentionally edited. Automated full-tree source-hash verification is now scripted but must be run on an authenticated checkout or checked in GitHub Actions before declaring final success.

## Progressive ordering

The [QUESTS.md](./QUESTS.md) roadmap contains six editorial quests: GraphQL data/UI, DOM games and extensions, Real-Time Forum, Social Network, Mini Framework, and Bomberman DOM. The parent-child relationships are source-explicit; the inter-parent order is recommended, not authoritative Galaxy placement.

**Important original source constraints:**

- `make-your-game`: no canvas/framework; DOM game with `requestAnimationFrame` and 60-FPS objective.
- `make-your-game/score-handling`: **Go** JSON API with standard Go packages only; it is not a JS-only backend.
- `real-time-forum`: Go, SQLite, Gorilla WebSockets, HTML/CSS and vanilla JavaScript; the original bans React/Vue/Angular and comparable frontend libraries/frameworks.
- `graphql`: platform-specific `((DOMAIN))` placeholder, real user credentials and JWT; no invented production endpoint or synthetic learner records.
- `mini-framework`: build the framework yourself without a prebuilt framework.
- `bomberman-dom`: source-explicit dependency on your `mini-framework`, plus Make Your Game's performance foundation; no Canvas/WebGL.

## First enrichment batch

- [GraphQL](./graphql/README.md): prerequisites; GraphQL query variants; username/email authentication; four UI sections including two SVG charts; hosting; data validation against GraphiQL; placeholder and historical-link caveats.
- [Make Your Game](./make-your-game/README.md): key-held movement; DOM and `requestAnimationFrame`; frame profiling; scoring, lives, pause/reset; exact source-versus-audit frame-rate nuance; valid asset and historical good-practices caveats.

**Coverage as of the first batch:** **2/11** individual source-confirmed subjects enriched; superseded by the Make Your Game extensions batch below.

## Automated quality gates

- `scripts/validate_full_stack_sources.py` checks 11 original statement prefixes, 11 official audit hashes and pinned source asset hashes using Git blob SHA calculations.
- `scripts/validate_full_stack_structure.py` checks all listed subjects, audit presence, individual guide section coverage when a guide exists, navigation, required asset existence and local links. It reports broken historical-source links as warnings without mutating them, while missing/duplicate guides and broken editorial links fail the strict 11/11 gate.
- No end-to-end CI result has yet been confirmed for this batch. Script creation is not a claim of test execution.

## Current outstanding acceptance work

1. Verify the actual latest feature-branch GitHub Actions result; earlier status lookups were empty and are **not evidence of success**.
2. Run full-repository source/structure and regression checks and resolve any real failures.
3. Complete live HTTP checks for externally linked resources, licensing/asset inventories, historical-link warnings and final prerequisite/peer-audit semantics.
4. Reconcile the unverified planning count **29** and source-informed quest order with authoritative named Galaxy nodes before claiming a final official curriculum sequence.

The ongoing dated implementation entries below preserve earlier batch history. No learner solutions or runtime deployments are claimed.

## Make Your Game extensions — 2026-11-05

Three additional original statement/audit pairs were checked directly against official `01-edu/public@master` and enriched with source-specific prerequisites, skills, milestones, independent checks and resources. **3/3 original README prefixes exactly match** the official texts after enrichment; original peer audits were not edited. This brings track enrichment to **5/11**, with **six subject guides remaining**.

| Project | Official statement blob SHA | Official audit blob SHA | Verified guidance |
| --- | --- | --- | --- |
| [Different Maps](./make-your-game/different-maps/README.md) | `34dca583e963e3e40d4bb6dbbfc5f8a806639881` | `33ba3682a9f8558b2c6c40c3dc57187f67eec70d` | Custom engine, >=3 unique maps, grouped tileset, DOM-only implementation, map/grid consistency, browser FPS |
| [History](./make-your-game/history/README.md) | `3e363f39f894fbbef82af9c131cf6a78d067cb82` | `638da37d512ba6530522348a6e7509fbc69d126d` | Story intro before gameplay, development at score waypoint, conclusion on victory/defeat, reset and DOM performance |
| [Score Handling](./make-your-game/score-handling/README.md) | `3b4d407d8ca7110194aab6fc297c1509ed6495b2` | `84c4936a0e115d82049672cfb7aec64463ad39a5` | Standard-library-only Go JSON HTTP API, GET/POST, five-entry ranking/pages, score/time, position percentile, API tests |

### Exact source-versus-audit and example caveats

- **Different Maps historical sample:** the example declares `columns: 5` and `rows: 5` but includes **30 tile entries**, not 25. The sample's arrow function references `this.tiles` though arrow `this` does not provide a reliable receiver for that object. The source was preserved; the guide explains dimension and lookup validation.
- **History:** required progression is a narrative introduction, a score-triggered development event and a conclusion on either win or loss. Different conclusions for victory versus defeat are *bonus*, not required. Story overlays should not compromise the base project's DOM-only and performance requirements.
- **Score Handling:** the **subject explicitly restricts Go packages to the standard library**, whereas the original peer audit permits “standard packages and Gorilla.” The guide recommends following the *stricter subject constraint* unless authorized assessors clarify. The backend must be in Go regardless of track label. The example JSON's `....` is illustrative and invalid as executable JSON; the rank-percentile display is an example, not a defined formula.
- **Source links:** each extension's `../README.md` parent link is valid in the reconstructed directory. Audit documents retain their original historical `../../../good-practices/README.md` links, which may not resolve after relocation and should remain unchanged; local-check warnings must distinguish source links from new editorial links.
- **Independent comparison:** original text prefixes and all six required reconstructed-guide headings were verified on the feature branch for all three projects. This is **not** proof of a full CI pass, runtime game performance, API operation or exhaustive external HTTP link availability.

### Next implementation

Enrich `real-time-forum` and its `typing-in-progress` extension from their official audits. Audit the historic cross-track Go Forum dependency and named WebSocket/SQLite resources. Then proceed to `social-network`, Electron, `mini-framework` and `bomberman-dom`. Run Full Stack source and structural validators in Actions and update `curriculum/AGENT.md` with each batch.

## Real-Time Forum and Typing in Progress — 2026-11-05

Two further Full Stack subject guides have been enriched and verified against upstream official 01edu statement text, bringing progress to **7/11 complete; four guides remaining**.

| Subject | Original README Git SHA | Canonical audit SHA | Confirmed editorial scope |
| --- | --- | --- | --- |
| [Real-Time Forum](./real-time-forum/README.md) | `33b7aa448c1fe506b45d3b6175ababd4b93d6bdc` | `27828cc698d6f35e363803989e9eaa9cc5b14448` | Go/SQLite/WebSockets and vanilla JS SPA, allowed packages, full registration fields, nickname/email login, category posts/comments, live authenticated private messaging, sidebar sort/presence and ten-message upward-scrolling pagination |
| [Typing in Progress](./real-time-forum/typing-in-progress/README.md) | `ae15e3dbb6895893e7f4cd5ce4660f9dadac2798` | `9c2565eee06e9164d3dbcc7319bac289f05d342c` | Two-user real-time typing events, animation, sender name, idle/stop handling, conversation routing, disconnect cleanup and two-browser audit behavior |

**Source preservation verified:** Both newly enriched README prefixes compare byte-for-byte as strings with the current `01-edu/public@master` copies; each new guide is separated exactly once and has all six required sections. No original peer-audit text was edited.

**Source-aware prerequisite placement:** The Real-Time Forum's original `../forum/README.md#Communication` link is broken in the reconstructed Full Stack directory. The [actual preceding Go Forum project](../01-Imperative-Go/forum/README.md) exists, and the new Real-Time Forum editorial guide links to that working cross-track path with its audit. Keep the broken historical source link intact and treat it as a warning.

**Detailed audit boundaries:**

- Real-Time Forum is not a React/Vue/Angular project. The official source requires one HTML file with vanilla JS routing, a Go backend, SQLite, allowed Go dependencies, and WebSockets.
- The original seven registration fields, both login identifiers, post/category/comment features, user-list sorting and private messages with name/date all remain required. Chat opens with the last ten messages, loads further groups of ten on upward scroll and avoids spamming requests.
- Typing in Progress is a separate extension: the animated username indicator must travel over WebSocket between two distinct signed-in users, disappear on stopping and work in either direction; a short timeout is permitted. Typing events should be private and ephemeral in the editorial design guidance, without inventing a persisted-message requirement.
- The Real-Time Forum source jokes about live video and screen sharing but retracts them; the subject does not actually require either. Peer-audit user profiles and image messages are bonuses.
- Historical original-audit links to Good Practices and an allowed-packages relative path may not resolve after relocation. Their original text is preserved.

**Status limitations:** This is specification/peer-audit enrichment, not a running forum implementation, working Go server, live WebSocket test or a confirmed passing GitHub Actions run. Remaining four enriched guides: `social-network`, `social-network/cross-platform-appimage`, `mini-framework`, `bomberman-dom`. Continue source integrity checks, local link review and final strict validator gating.

## Social Network and optional Electron messenger — 2026-11-05

Two additional original instructions and audit pairs have been inspected and enriched, bringing the current Full Stack reconstruction to **9/11 enriched subject READMEs**. Only `mini-framework` and `bomberman-dom` remain.

| Subject | Official original README SHA | Canonical audit SHA | Commit |
| --- | --- | --- | --- |
| [Social Network](./social-network/README.md) | `ac1678faec5517c8fc872202b4dc1bd7b0497a11` | `c54712ebb99dab6f62f7012b13e4a987d4bd8cfb` | `63dc981` |
| [Cross-Platform AppImage](./social-network/cross-platform-appimage/README.md) | `bc7bffbb07782fe7f2f4cb11d434026fd9d4470f` | `1b2ea8f4ee4d651908071be8c8480d123b551ec9` | `888e996` |

Both current README original prefixes **exactly match** the corresponding official `01-edu/public@master` statement text. Each enriched README has one editorial boundary and all six mandatory guide sections. Audits were read, not edited.

### Source-specific semantic findings

- **Frontend framework:** Social Network explicitly **requires a JavaScript framework**, unlike Real-Time Forum's explicit ban. This is a major assessment difference, not an editorial choice.
- **Backend infrastructure:** Go backend, SQLite database, versioned migrations, cookie/session authentication and **two separate Docker images** are mandatory and audited. Images are required for both frontend and backend.
- **Identity/privacy:** Five required registration fields plus three optional fields; public follows are immediate but private follows require requests. Public/private profiles and three post visibility levels require server-side access control.
- **Groups/messages/notifications:** Group invite/join flows, member-only posts and events with Going/Not Going voting, private/group WebSocket chats with emoji, notifications separate from direct messages and visible across pages. The source states a one-direction-follow chat eligibility rule and an additional condition for immediate delivery; both are highlighted separately.
- **Electron optional extension:** Must interact with the real Social Network website/service, use email/password sessions surviving restarts until logout/expiry, support real-time browser-to-desktop chat/presence, cached read-only offline messages, interactive search and installation on Windows, Linux and macOS. Windows/macOS VM verification appears in the canonical audit; no VM run has been performed.

### Validation limits and next work

Neither the actual Go services, SQLite migrations, two Docker images, Electron packaging nor browser/VM flows have been implemented or run as part of documentation reconstruction. The source-and-audit comparisons above establish documentation fidelity only. The Full Stack source/structure validator scripts remain in CI but their latest green run is not yet independently confirmed.

Next enrich [Mini Framework](./mini-framework/README.md) and [Bomberman DOM](./bomberman-dom/README.md), then tighten guide coverage to strict **11/11**, validate all new local links, inventory remaining original assets and external resources, and reconcile Galaxy placement independently.

## Final two subject guides and strict coverage gate — 2026-11-05

**Coverage:** 11 of 11 source-confirmed Full Stack subject READMEs now have an original-preserving, individually written `## Reconstruction learning guide` containing six required headings. Previously reported 2/11, 5/11, 7/11 and 9/11 counts are historical batch checkpoints, not the current state.

| Subject | Upstream original README SHA | Canonical audit SHA | Guide commit |
| --- | --- | --- | --- |
| [Mini Framework](./mini-framework/README.md) | `e32819932501cdb93dd178f230e575a98d819104` | `4d5c5c288bcc927c5b237235b89a4fd6fea42aca` | `4b31f6a` |
| [Bomberman DOM](./bomberman-dom/README.md) | `28b6f037d9cb7d51e3a7db67e5e36cb7548bedcb` | `f823573ee5f7fe2a234c2fd6aaab951a2fc1af95` | `bc5f5e1` |

The original statement prefix of both new guides was compared directly against `01-edu/public@master`; **both exact text matches**. Both have exactly one editorial boundary and all six required heading names. Source statement/audit bytes remain unmodified.

### Preserved source-specific requirements

- **Mini Framework:** Build the DOM abstraction, router, state and event handling *from scratch* without a competing high-level framework; produce explanatory Markdown docs and a TodoMVC example matching visible controls **and underlying classes/IDs**. Source audit tests adding, toggling, deleting, double-click editing, active/completed filtering, clear completed, remaining counter and route URL changes. Virtual DOM, data binding and templating are possible design alternatives—not three simultaneous requirements.
- **Bomberman DOM:** **Explicitly depends on the learner-built Mini Framework**, with Make Your Game's 60-FPS/DOM performance principles and a real-time WebSocket lobby/chat. No Canvas/WebGL or another framework. Must handle two-to-four players, nicknames, waiting room, ten-second countdown, three lives, fixed map, walls/destructible blocks, explosions and **three mandatory power-ups** (Bombs, Flames, Speed).
- **Count/timer discrepancy:** Bomberman instructions say “more than 2 players” waiting for 20 seconds, while the canonical **audit explicitly starts the ten-second countdown with two players after 20 seconds**. The guide documents this difference and favors testing the explicit two-player audit case; it does **not** rewrite the historical source. Four players start the ten-second countdown immediately on the fourth arrival.
- **Bonus boundary:** Co-op AI, extra power-ups, ghost mechanics and team mode are bonus only. Existing historical `../good-practices/README.md` link is not valid in the reconstructed location; editorial guidance directs learners to the official page without modifying the original.

### Quality-gate enforcement

- `scripts/validate_full_stack_structure.py` now **fails** if any of the 11 subject folders lacks exactly one separately marked guide. The six required sections, missing new editorial local links, nav files and pinned assets remain hard failures, while historical source/audit link failures are warnings.
- `scripts/test_full_stack_validators.py` adds **11 isolated synthetic regression tests**: clean roster, absent guide, duplicate guide, missing section, broken editorial link, preserved historical-link warning, original statement alteration, allowed editorial change, canonical audit alteration, missing source asset and fenced-code link examples.
- `.github/workflows/validate-curriculum.yml` runs the new regression suite before its Full Stack source/structure gates. **Writing tests and wiring them to CI is not a passing test result.** An authenticated GitHub Actions run and full live URL audit are still outstanding.

### Remaining acceptance checks before certifying Full Stack

1. Inspect the current feature-branch Actions run, execute source-hash/structure/regression scripts in a full checkout and resolve any actual failures.
2. Perform an exhaustive local-link and external URL audit, verify original source asset inventory beyond `make-your-game/resources/59fps.jpeg` and mark obsolete official links explicitly without editing historic originals.
3. Complete exercise-by-exercise semantic/peer-audit comparison beyond documented guide presence and reconcile the historical **29** planning count with a source-backed named Galaxy list. The verified current Full Stack directory contains **11** statements, not 29.
4. Review any ordering constraints in the authoritative Galaxy before claiming the six editorial quests represent official unlock order.

No Go/JS learner projects, Docker containers, Electron packages or game runtime tests have been implemented or certified by the curriculum-documentation work.


## Source-roster hardening and resource inventory — 2026-11-05

- **Direct repository evidence:** All eleven current subject READMEs contain exactly one editorial guide boundary. Key cross-track editorial targets exist in the feature branch: `01-Imperative-Go/INDEX.md`, `01-Imperative-Go/forum/audit/README.md`, and `01-Imperative-Go/good-practices/README.md`. The original `make-your-game/resources/59fps.jpeg` is present with the pinned official blob SHA `345606144d96b3aad18de0c5b6c99b4c526eaf1d`.
- **Historical link distinction:** `../forum/README.md` and `../good-practices/README.md` are examples of outdated relative links within original upstream instructions. They are **preserved verbatim**; new editorial references navigate to the verified cross-track locations. Other historical audit links remain warnings until exhaustive local-link reporting is complete.
- **Manifest roster security:** `scripts/validate_full_stack_sources.py` and `scripts/validate_full_stack_structure.py` now require the **exact eleven confirmed subject names**, not just a count or whatever a mutable manifest declares. `scripts/test_full_stack_validators.py` now tests that replacing one named project with a fabricated subject while keeping the count constant fails both gates.
- **External resource inventory:** Added `scripts/audit_full_stack_links.py`, adapted from the Architecture offline inventory. The curriculum GitHub Actions workflow now executes its deterministic offline URL inventory. Optional `python3 scripts/audit_full_stack_links.py --check --output full-stack-links.json` checks live HTTP status and redirects when run from a network-enabled checkout. **No comprehensive live URL reachability result is claimed.**
- **Commits:** `693eef1` refresh QUESTS checklist, `fdbfb12` exact source roster, `6723dbd` exact structure roster, `43238db` regression scenario, `bdcbda4` URL checker and `c24f0fe` CI integration.
- **Next:** Check actual CI run, finalize real-tree source/structure results and external URL availability, then audit Galaxy placement and the old 29-subject planning figure. See `curriculum/AGENT.md` for a resumable handoff.


## Direct full-roster source-prefix verification — 2026-11-05

A fresh, independent, remote-file comparison through the connected GitHub repository service fetched **all eleven current Full Stack subject READMEs** and their **eleven matching upstream `01-edu/public@master` READMEs**. For each of the eleven:

1. The content preceding `\n---\n\n## Reconstruction learning guide` is **exactly equal** to the official upstream original statement text.
2. The README has **exactly one** editorial guide separator.
3. All **six required guide headings** are present.

**Result: 11/11 original text prefixes exact, 11/11 single-guide markers, 11/11 complete guide-section sets.** This is concrete source and section verification against live GitHub repository files. It does **not** mean the course exercises themselves have been solved or tested. Original audit blob SHA verification and the image SHA are separately pinned in `SOURCE-MANIFEST.json`.

The connected GitHub commit-status and commit-associated workflow-run queries for `6e86d4a` each returned **empty arrays**. Treat end-to-end GitHub Actions outcome as **unconfirmed**, not as passed or failed. Use the repository Actions interface or an authenticated GitHub checkout to obtain the current run's actual conclusion.

**Next:** Execute `python3 -m unittest scripts.test_full_stack_validators -v`, `python3 scripts/validate_full_stack_sources.py`, `python3 scripts/validate_full_stack_structure.py` and `python3 scripts/audit_full_stack_links.py` in the actual checkout. For live links, run `python3 scripts/audit_full_stack_links.py --check --output full-stack-links.json`. Only after test results, redirects, resource licenses and Galaxy prerequisites are reviewed should the track receive final acceptance.


## Actual GitHub Actions failure diagnosis and successful rerun — 2026-11-05

**GitHub Actions evidence:** [Successful curriculum validation run 41975397530](https://github.com/Vict1111-code/learning-platform/actions/runs/41975397530) completed with **success** at commit `f72fbfb66866d33af5f7df6dc54feec416c48f14`. Its run job `127072945823` shows all mandatory steps completed successfully. This supersedes earlier notes saying CI had never been confirmed; it does **not** preempt checking later commits.

The preceding failed [run 41975297922](https://github.com/Vict1111-code/learning-platform/actions/runs/41975297922) was inspected through its detailed Actions log. Failure cause: newly adapted `scripts/audit_full_stack_links.py` erroneously set both `BASE` and the report `track` to `02-Full Stack-Rust`. The inventory raised `FileNotFoundError` on `02-Full Stack-Rust/make-your-game/README.md`. Corrected both to `03-Full-Stack-JS` (commit `f72fbfb`), after which the entire workflow succeeded. A new regression assertion now checks the auditor's **unpatched configured root** rather than relying only on a synthetic patched directory (commit `528a2e1`); check the subsequent run to certify that assertion.

### Successful runner diagnostics

| Gate | Recorded runner result |
| --- | --- |
| Full Stack synthetic source/structure regression suite | **12 tests passed** (before additional configured-root assertion) |
| Full Stack original source integrity | **11 subject statements + 11 audits + 1 asset; 0 errors** |
| Full Stack structure and editorial links | **11 subjects; 0 errors, 12 historical-link warnings** |
| Full Stack offline external URL inventory | **109 unique external URLs; inventory successful** |
| Architecture source/structure and regression gates | **Passed**; Architecture source manifest: 8 subjects, 8 audits, 2 legacy audits, 1 asset |
| Piscine strict validator | **0 broken local links, 0 warnings** |
| Overall curriculum validation job | **Success** |

**Historical-link warnings:** The 12 Full Stack warnings concern unmodified original README/audit relative links pointing to legacy `good-practices` or `forum` paths. They are not errors in newly authored editorial links. Preserve the original lines for provenance.

**URL inventory breakdown:** Directly read all eleven reconstructed Full Stack READMEs and counted **109 distinct external URLs**: 76 occur in historical sections, 39 in editorial sections, with six shared. Therefore 70 original-only URLs and 33 editorial-only URLs. These are static counts and not 109 confirmed HTTP successes.

**Next acceptance work:** Inspect the latest GitHub Actions run after the regression addition and documentation changes; run live `--check` resource audits in a network-enabled environment; verify official Galaxy ordering and the old planning count of 29. The [source-aware prerequisite matrix](./PREREQUISITES.md) now records explicit, recommended and optional dependencies separately.

## Live external URL audit execution — 2026-11-05

- **Automated strict curriculum gate:** Latest checked [Validate curriculum run 41975992086](https://github.com/Vict1111-code/learning-platform/actions/runs/41975992086) completed **successfully** at `cc1ca442` (before adding the separate external-resource workflow). The previous current handoff run [41975605086](https://github.com/Vict1111-code/learning-platform/actions/runs/41975605086) also completed successfully.
- **Dedicated live HTTP audit:** Added [`.github/workflows/audit-full-stack-resources.yml`](../../.github/workflows/audit-full-stack-resources.yml), which runs on relevant changes to the branch and can be dispatched manually. It invokes `scripts/audit_full_stack_links.py --check --timeout 5 --workers 12 --output full-stack-links.json` on GitHub's network-enabled runner. This is informational: third-party HTTP failures do **not** fail the strict curriculum gate.
- **Audit evidence retention:** Uses `actions/upload-artifact@v4` to retain the machine-readable `full-stack-links.json` for 30 days in the live-audit run. An actual URL outcome should only be reported after inspecting that run's logs or artifact.
- **Platform placeholder handling:** The GraphQL source contains `https://((DOMAIN))` placeholders tied to an authenticated campus installation; no guessed hostnames or synthetic HTTP requests are permitted. Such entries are tagged `platform_placeholder` rather than incorrectly marked unreachable. The URL normalizer also trims Markdown backticks from inline code. Regression tests cover both cases.
- **Run started:** [Live external resource audit 41976012274](https://github.com/Vict1111-code/learning-platform/actions/runs/41976012274), launched on `b8e98907`; **in progress at initial inspection**. The related curriculum validation run `41976012150` was also in progress. Subsequent entries must record the actual conclusions.
- **Remaining judgment:** Classify real HTTP failures as removed content, authorization/rate-limiting/robots restrictions, temporary outages, obsolete-but-redirected content or campus-only references. Do not rewrite original statement/audit links. Repair clearly obsolete **editorial** URLs separately, and verify Galaxy order and the historical planning count 29.

## Live HTTP audit results and editorial link corrections — 2026-11-05

The dedicated network-enabled [live resource audit 41976179112](https://github.com/Vict1111-code/learning-platform/actions/runs/41976179112) completed **successfully** on commit `ee93c2c1`, and [strict curriculum validation 41976179248](https://github.com/Vict1111-code/learning-platform/actions/runs/41976179248) also **passed** on that same commit. The live audit ran from GitHub's hosted network-enabled runner with bounded timeout/concurrency. Its JSON report is available in the **full-stack-url-audit** workflow artifact.

| Latest outcome | URLs |
| --- | ---: |
| Unique normalized external URLs | **107** |
| HTTP reachable | **102** |
| Platform-specific `((DOMAIN))` placeholders (not probed) | **3** |
| HTTP 403 / access restricted | **2** |
| Other HTTP errors or network failures | **0** |

**Diagnosed and repaired:**

1. The earlier [run 41976012274](https://github.com/Vict1111-code/learning-platform/actions/runs/41976012274) counted 108 references and reported 101 reachable, three platform placeholders and four HTTP errors. One 404 was an **outdated editorial OWASP JWT link** in the GraphQL guide: replaced with the current OWASP Authentication Cheat Sheet (commit `0d97294`). The original official GraphQL statement was unchanged.
2. A second 404 was **not a real URL failure**: the Markdown reference `[Transform](https://developer.mozilla.org/en-US/docs/Web/CSS/transform)/` was parsed with a trailing `)/`. The link auditor now removes this spurious adjacent Markdown suffix while retaining legitimate URL parentheses (commit `83f3e80`). A regression case (commit `ee93c2c`) prevents reintroduction.
3. Three campus-specific GraphQL endpoints use `https://((DOMAIN))` and cannot be verified without an authorized installation hostname. They are correctly classified as `platform_placeholder` rather than guessed or falsely failed.
4. The **only two remaining 403s** are historical original instructions linking to Medium posts: `https://medium.com/@BuildMySite1/javascript-templating-what-is-templating-7ff49d97db6b` and `https://medium.com/rungo/anatomy-of-channels-in-go-concurrency-in-go-1ec336086adb`. HTTP 403 does **not prove deletion**; these may be bot/access restrictions. Keep the original source intact and, if necessary, add independent accessible editorial explanations rather than rewriting canonical instructions.

The normalized unique count is now **107**, reduced by correcting editorial/reference extraction; earlier static counts of 109 and 108 are snapshots before those changes, not current reachability results. The live audit is an HTTP reachability check, **not an assurance of content accuracy, legal licensing, or complete Galaxy semantic fidelity**.

**Current acceptance:** All 11 original instruction prefixes, 11 peer audits and the original 59fps.jpeg asset are source-hash protected; 11/11 editorial guides and prerequisites are committed; strict tests and the current live link-check workflow passed. Remaining work is authoritative official Galaxy order/29-node reconciliation, final resource content licensing/semantic review, and any future CI regressions. No learner project solutions or runtime applications are implied.

