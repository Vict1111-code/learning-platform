# Full Stack (JavaScript) — Reconstruction validation log

**Updated:** 2026-11-05  
**Working branch:** `feat/piscine-progressive-quests`  
**Status:** First implementation batch; source preservation and structure checks committed, comprehensive semantic and runtime checks pending.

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

**Coverage:** **2/11** individual source-confirmed subjects enriched, **9** still pending.

## Automated quality gates

- `scripts/validate_full_stack_sources.py` checks 11 original statement prefixes, 11 official audit hashes and pinned source asset hashes using Git blob SHA calculations.
- `scripts/validate_full_stack_structure.py` checks all listed subjects, audit presence, individual guide section coverage when a guide exists, navigation, required asset existence and local links. It reports broken historical-source links as warnings without mutating them; it reports missing enrichment for nine remaining projects as warnings during this incremental phase.
- No end-to-end CI result has yet been confirmed for this batch. Script creation is not a claim of test execution.

## Remaining work

1. Execute and inspect source/structure gates in GitHub Actions. Fix actual new editorial broken links and document preserved historic ones.
2. Enrich all three Make Your Game extensions (especially Go scoreboard backend) individually from their source/audit requirements.
3. Enrich Real-Time Forum and Typing in Progress, then Social Network and Electron extension, followed by Mini Framework and Bomberman DOM.
4. Verify every original source asset, relative resource pointer, external URL, special grading rule and prerequisite placement. Confirm or reject the historical count of 29 against named Galaxy nodes.
5. Extend validators with regression tests and stricter all-guide coverage after all eleven subjects are enriched; update `curriculum/AGENT.md` after every batch.

No learner project solutions or runtime deployments are being claimed as part of these documentation changes.
