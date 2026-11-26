# Official 01edu Curriculum — Missing-Project Discovery and Recovery Register

**Established:** 2026-11-06  
**Working branch:** `feat/piscine-progressive-quests`  
**First-party source:** [01-edu/public](https://github.com/01-edu/public) (pin a revision for every inventory run)  
**User archive sources:** [Vict1111-code/01edu_public](https://github.com/Vict1111-code/01edu_public) and [Vict1111-code/Branch-AI](https://github.com/Vict1111-code/Branch-AI)  
**Current target:** [learning-platform](https://github.com/Vict1111-code/learning-platform)

## Verified pinned first-pass inventory — 2026-11-06

An authoritative **non-truncated** first-party Git Trees API inventory is now available, contrary to the earlier discovery limitation:

- Official `01-edu/public` commit `cf255dd85e85da3dfd55aee4873c89b25c14b04c`, `subjects/` tree SHA `b78ec066b3c1123fc72c65d983aa5190c3f29d79`: **807 immediate entries**, of which **801 are directories**. An upstream directory is not automatically a Galaxy project.
- Reconstructed `learning-platform` feature branch comparison baseline commit `69983e2d3047305f48975f195dc3797f76b1341a`, `curriculum/` tree SHA `3c9859df69cf89b4e0f91b88844d7c3898e7b8df`: **15 track/Piscine subtrees** fetched recursively, **all non-truncated**.
- First-pass exact-name directory-segment intersection: **346** upstream names found somewhere under the curriculum, **455** upstream names without an exact-name match. These are **455 candidate differences, NOT 455 certified missing projects**. Renames, aliases, source-only helpers, non-Galaxy subjects and path semantics still require manual classification; present names do not certify source equivalence.
- Complete snapshot evidence: [OFFICIAL-SUBJECT-DIFF-2026-11-06.json](./OFFICIAL-SUBJECT-DIFF-2026-11-06.json) (first-pass commit `b67eb71`). This result is tied to the pinned baseline before new recovery commits and must **not** be reported as a live current-branch count.

**First individually verified recoveries:** Official `subjects/btreeapplypreorder`, `subjects/btreeapplypostorder` and `subjects/btreesearchitem` were each confirmed as original official Go exercises, absent by slug in the pinned baseline, and restored with original README bytes plus separately marked editorial learning guides into Go Piscine Quest 05. Their original upstream Git blob hashes are `5c9f154a68298d1bc8ecc5b501603d4123be6556`, `4c5f6121bc9987491dc681642d61c728bb8cda02`, and `a364f57a5207d0f9eed2f5e19816539bd3e62211`, respectively. The expected `subjects/<slug>/audit/README.md` paths have **not** been established as available; no private audits or assets were invented. New source-prefix validation: `scripts/validate_recovered_go_bst.py`, included in curriculum CI. Go Piscine indexed folders should increase from 118 to **121**, and all Piscine exercise folders from 404 to **407**, pending post-commit CI confirmation.

**Additional manual-review candidate:** `btreeprintroot` is also present officially but its published example uses `printRoot` while expected function declares `PrintRoot` with a different tree shape from the other Quest 05 subjects; hold for separate semantic placement/source-contract investigation rather than silently altering it.

### Further Go Piscine recovery batch (2026-11-06)

Ten more source-backed original Go exercises were located in the pinned official directory tree and recovered: `alphacount`, `checknumber`, `countalpha`, `countcharacter`, `cameltosnakecase` (Quest 03), `addfront`, `countnegative`, `chunk` (Quest 04), and `digitlen`, `canjump` (Quest 06). Pinned official subject directories contained **ten README.md files and seven source main.go examples**, but **no audit/ directories**. All seventeen original files are preserved; editorial guides follow the source boundary. `RECOVERED-EXERCISES-2026-11-06.json` pins the exact original blob SHA for each; `scripts/validate_recovered_go_exercises.py` checks original prefixes, runners, and quest navigation in CI.

**Functional caveats:** `alphacount` and `countalpha` are distinct official subjects with overlapping learning outcomes; they were not consolidated. `canjump` demands **exact** jumps, not maximum allowed jumps. The `chunk` output is side-effect printing, not a returned slice. Do not overwrite these contracts to match conventional algorithms.

From the **original pinned 455 unmatched-name candidates**, thirteen names have now been individually recovered in two Go batches, leaving **442 unresolved candidates in that baseline**. This is *not* a recomputed global current-tree diff and not an assertion that every remaining candidate is an exercise. Eight-Piscine indexed folder total is now **417**, pending source CI on latest commits.

### Cross-language recovery batch — Rust Piscine (2026-11-06)

Recovered three individually verified official Rust exercises absent from the pinned baseline, each from `01-edu/public@cf255dd85e85da3dfd55aee4873c89b25c14b04c`:

- `binary_search`: source README Git blob `fb98d17f908971c29267907d3cbeade817f2cd25`; returns `Option<usize>` for a sorted borrowed `&[i32]`.
- `flat_tree`: source README Git blob `b61ae6470eea02f6def16c671c498c880ba6728d`; original `main.rs` example Git blob `12604a06244a639a4a687c90bed3e6e8892fdaba`; uses a borrowed `BTreeSet<T>` to produce ordered owned values.
- `is_anagram`: source README Git blob `53375e686806a302056b44ad3ce4e607692e9815`; checks anagrams between borrowed strings.

All three official source directories were inspected and contain **no public `audit/`**; only `flat_tree` contains a `main.rs` support file, which was restored. The original text is preserved before a separately marked editorial learner guide. See [Rust source manifest](./00-Piscines/piscine-rust/RECOVERED-RUST-SOURCES-2026-11-06.json) and `scripts/validate_recovered_rust_exercises.py`; Quest 03 now has **31** exercises, the Rust Piscine **92**, and the eight Piscines **421** after insertion_sort recovery. These totals are subject to verifying CI after workflow integration.

The original comparison's unmatched-name candidate remainder decreases **442 → 438** after four confirmed Rust restorations. This is not a fresh official-to-current full-tree comparison. `insertion_sort` is a confirmed official Rust subject also under review but deliberately **not recovered yet** because its original directory includes `Insertion-Sort-demo.png`; it was subsequently recovered with byte-identical Git blob along with the README and `main.rs`.


### Original insertion_sort asset recovery (2026-11-06)

The first-party `subjects/insertion_sort` tree was examined at pinned official commit `cf255dd85e85da3dfd55aee4873c89b25c14b04c`; it contains exactly the README (`d581fa3f56865976cde75beaccb3dc70f71f046b`), sample `main.rs` (`cdd55c7d06070344a407a9cf153e79dfa6dd2ee4`) and `Insertion-Sort-demo.png` (`a1b886391fe845cccdf0bbd3162854c88252fc8f`). The binary PNG was read via official GitHub base64 endpoint and recreated with the GitHub Git Blob API; Git returned the **identical Git blob SHA**. It was committed using the Git Trees/Commit API without a lossy encoding. Original README and main.rs then added separately. All three source files are present in Rust Quest 03/insertion_sort; the original README text is retained before an editorial guidance divider.

The Rust Piscine guide and parent QUESTS were both updated, and the `RECOVERED-RUST-SOURCES-2026-11-06.json` manifest now records the fourth Rust recovery including binary asset hash. `scripts/validate_recovered_rust_exercises.py` checks all four README original-prefix hashes, sample runners, original PNG and navigation. This brings Rust Piscine to **93** indexed exercises and all eight Piscines to **421**. The pinned baseline unmatched-name queue becomes **438** candidates after 17 independently verified recoveries (13 Go + 4 Rust); candidate classification is still outstanding. No learner implementation or original grader was run.


### Additional original Rust recovery (2026-11-06, eight total Rust recovered)

Four original upstream Rust directories `reverse_it` (README SHA `4f4e203a29f4e33001b0daadec67b08b1f149a46`, main.rs SHA `75d0e6e26cec1a1f83593631a5dbc502ac90cb3b`), `matrix_multiplication` (README `26e9487f7bff681f3f1afaec93837827f2256fcd`, runner `373500e84710466ac066b63736bea29885cae5ad`), `matrix_display` (README `73944e52ad5567af8377d2eec9d4a25238981551`, runner `cbc34ec577b544be3262be16241abd1808b80497`), and `macro_map` (README `42fa581f6ee0eb93efbac3fca10513ecd8592d9d`, no runner) were verified from pinned `01-edu/public@cf255dd8` and all authentic text files recovered. No `audit/` files exist in these four pinned first-party subject roots. **Do not conflate the two `Matrix` types:** multiplication's tuple structure is different from Display's `Vec<Vec<i32>>` wrapper.

Placed `reverse_it` and `matrix_multiplication` in Rust Quest 03; `matrix_display` and `macro_map` in Quest 04. Both quest guides and root `QUESTS.md` were synchronized. Updated pinned Rust manifest to 8 subjects and extended the CI source-integrity validator across both quests. Current Rust Piscine total **97**, total eight Piscines **425**. Original pinned unmatched-directory candidates after 21 verified Go/Rust recoveries: **434 unresolved classifications**, not 434 certified missing exercises. Check current GitHub Actions run before claiming updated integrity validator passes.

### Five additional official Rust subjects and exact asset recovery — 2026-11-06

Recovered source-backed `matrix_determinant` (`37b0a96f364d659616c87e2e4cbf5f64b4611070`), `matrix_transposition_4by3` (`34a18bbdc01b2c0b901a0fe0c9a07a0c764e4b10`), `slices_to_map` (`7f04ca10da43eba35fe1ee1018c0b232ac1068ed`), `roman_numbers_iter` (`4c9de39d328bc1ea991ef3e4c7df10ed68d15cf4`), and `step_iterator` (`8da1adae485a1cf9fa2b57064aa6aa33a578c0a7`) from the pinned official `01-edu/public@cf255dd8` source. These source directories were enumerated; none contains a public `audit/`. The determinant task also includes official `main.rs` (`33ef98afc8eb5c91a75ba470d4ed237f0ab5348b`) and `determinant-of-a-3x3-matrix-formula-3.png` (`a513cdb8acbdd18bb0f448a652631fab1afe728e`), both restored. The PNG was uploaded as binary via GitHub Git Blob creation, and **Git confirmed an identical SHA** to the upstream original. The original README text is preserved before an editorial divider.

Three tasks were added to Rust Quest 03 and two to Quest 04. `roman_numbers_iter` is source-proven to require the preceding `roman_numbers` project; the new source checker enforces this ordering. An intermediate indexing mistake placed `step_iterator` in Quest 03 of the parent index, but this was fixed before completion. Final quest totals: Quest 03 **37**, Quest 04 **14**, Rust Piscine **102**, eight Piscines **430**. `RECOVERED-RUST-SOURCES-2026-11-06.json` now pins **13** original Rust subjects; `scripts/validate_recovered_rust_exercises.py` validates original hashes, the diagram, example runners, navigation and RomanNumber prerequisites. The original 455 unmatched-name candidate set now has **26 source-backed recoveries** (13 Go and 13 Rust), leaving **429 unmatched-name candidates** needing classification, not 429 certified missing Galaxy projects. Confirm the latest Actions outcome before claiming CI success for the updated manifest.

### Refreshed pinned official-versus-current comparison and JavaScript recovery (2026-11-06)

Fresh comparison of first-party `01-edu/public@cf255dd85e85da3dfd55aee4873c89b25c14b04c` (`subjects/` tree `b78ec066b3c1123fc72c65d983aa5190c3f29d79`) against the feature branch at immutable `f92679c5216f4f853920dd7356473b5abef45ca3` (`curriculum/` tree `2d0c7781d4ae9408e26c5b7036852b75d8aa54a4`) enumerated all fifteen local track trees with **no truncation**. Of **801** official immediate subject directories, **372** had an exact-name directory segment match and **429** were unmatched candidate names. These figures independently verify that the prior 26 individually recovered subject names closed 26 of the original 455 exact-name differences, with no new unmatched official root names. Source: [refreshed pinned comparison](./OFFICIAL-SUBJECT-DIFF-REFRESH-2026-11-06.json), commit `bced096`. This method **does not certify Galaxy membership, alias equivalence, completeness of individual original files, or actual count of missing projects**.

Three additional unambiguously JavaScript first-party subjects from that refreshed list have now been recovered under the JavaScript Piscine Quest 02: `js-nested-array-reverser` (original README Git blob `24ed0888817fdbb39da5bd0ccbea6563ab2442c3`), `js-bubble-sort-analyzer` (`c6a2c934cdb60e5df87e6d4689ecd55b210c0e3d`), `js-insertion-sort-analyzer` (`39986a54b9d5e3082ab9d75741cf78eddf1c0421`). All three pinned original source directories contain **only their README.md**, with no companion sample, peer-audit directory or asset. Original statements are reproduced in byte-exact prefixes; appended editor guides emphasize input/output contracts, comparator functions and exact iteration/swap counts. Quest 02's guide and the parent `QUESTS.md` were synchronized to 22 exercises after correcting a temporary formatting mistake. `RECOVERED-JS-SOURCES-2026-11-06.json` pins sources; `scripts/validate_recovered_js_exercises.py` checks source prefixes, guide sections and navigation, integrated in curriculum CI. Current JavaScript Piscine **101** exercises (formerly 98), across eight Piscines **433** (formerly 430). The refreshed pinned baseline's 429 unmatched-name candidates would become **426** after these three new named restorations; this is a derived residual, not a newly computed complete tree diff.

### DOM variant semantic triage and two complete original DOM subjects — 2026-11-06

Individually compared first-party README source text for `get-them-all` versus `get-them-all-dom`, `gossip-grid` versus `gossip-grid-dom`, `fifty-shades-of-cold` versus `fifty-shades-of-cold-dom`, and `build-brick-and-break` versus `build-brick-and-break-dom`. **None** of the four source pairs has an identical Git blob, though the `get-them-all` versions overlap heavily. The unsuffixed originals already appear in reconstructed JS Quest 06. The four `-dom` variants each have extra source fixtures, so they remain `alternate-source-preserved` after the subsequent complete first-party fixture recovery; alternate requirements remain unverified as independent Galaxy unlocks. Exact source variant hashes and lists of supporting HTML/JS files are documented in [JS-DOM-VARIANT-RECONCILIATION.md](./JS-DOM-VARIANT-RECONCILIATION.md).

Two distinct first-party **text-only** subject directories were fully recovered: `first-words-dom` (source README SHA `302341a6b953a53a14f189495fac16be3efd5913`), and `action-reaction-dom` (`1dffd1e1e0b529fdba45da8ef2a6eddbd09ac52a`). Both source trees contain only README.md and no audit or runner. The original text has its own source-hash-protected prefix with clearly separated editorial learning guide. Both inserted in JS Piscine Quest 06 directly after `get-them-all`, index and guide synchronized. Added [JS DOM source manifest](./00-Piscines/piscine-js/RECOVERED-JS-DOM-SOURCES-2026-11-06.json), [validator](../scripts/validate_recovered_js_dom.py) and workflow step. [GitHub Actions run 42258249781](https://github.com/Vict1111-code/learning-platform/actions/runs/42258249781) **passed** on CI integration commit `62e2fff`. Quest 06 increases from 12 to **14** exercises. JavaScript Piscine now **103**, total eight Piscines **435**. Original refreshed source diff's 429 pending names after Rust work, less 3 JS algorithm recoveries and 2 DOM recoveries, gives **424 remaining unmatched-name candidates** (not certified missing official Galaxy nodes, and not a newly recomputed full-tree diff).

### Complete source recovery of four optional DOM original versions (2026-11-06)

The original `get-them-all-dom`, `gossip-grid-dom`, `fifty-shades-of-cold-dom`, and `build-brick-and-break-dom` are now **fully preserved alternative official source directories**, not asserted separate required Galaxy exercises. All four source README statements and **seven** original HTML/JavaScript fixture files were copied verbatim from pinned `01-edu/public@cf255dd8` with original Git blob identities. Their complete originals, source-hash manifest and optional variant index live under [`00-Piscines/piscine-js/source-variants/`](./00-Piscines/piscine-js/source-variants/README.md) outside the normal quest exercise directories. See [version comparison and resolution](./JS-DOM-VARIANT-RECONCILIATION.md). The source-integrity CI `scripts/validate_js_dom_alternates.py` verifies four original instruction hashes, all seven companion fixture hashes and optional navigation.

An initial staging directory directly beneath Quest 06 was treated as an extra unlisted exercise by the strict general Piscine validator; rather than weakening the validator or falsely adding four required exercises, the entire identical Git tree was moved into the separate `source-variants` appendix, links repaired, and CI repeated. [Actions run 42259709416](https://github.com/Vict1111-code/learning-platform/actions/runs/42259709416) **passed** across the curriculum workflow. All eight Piscines therefore remain **435 required indexed exercise folders**. Exact-name candidate residual is arithmetically **420** (429 pre-JS refreshed candidates − five JS required-subject recoveries − four separately named alternative-source directory slugs); this is **not 420 confirmed missing projects** and no new full snapshot has been generated since preservation of these sources.

### Content-based full-root inventory — 2026-11-25 (supersedes the 420 residual)

New [`OFFICIAL-SUBJECT-INVENTORY-2026-11-25.json`](./OFFICIAL-SUBJECT-INVENTORY-2026-11-25.json), generated by [`scripts/inventory_official_catalog.py`](../scripts/inventory_official_catalog.py) against pinned `01-edu/public@cf255dd8` (`subjects/` tree `b78ec066`, non-truncated, 3,505 entries) and `learning-platform@master` `b3719174`. All **1,472** official Markdown files used were verified against their pinned Git blob SHAs.

**Why the earlier figure was incomplete:** the 2026-11-06 diffs compared only the **801 top-level** `subjects/` directory names. The official tree actually holds **1,233 subject roots** (directories with a README outside `audit/`). Nine top-level directories are containers with no README of their own (`AI.GO`, `ai`, `cybersecurity`, `devops`, `gaming`, `java`, `mobile-dev`, `samecase`, `user-experience`); their nested subjects were never compared. Name matching also produced false positives.

**Method:** each root is matched by content: official README bytes as prefix of a local README (`present-exact`), normalised text containment or an identical original blob (audit/runner/asset) (`present-adapted`), same slug with no matching content (`name-collision`), else `absent`.

| Status | Roots |
| --- | ---: |
| present-exact | 564 |
| present-adapted | 9 |
| name-collision (different subject with the same slug) | 4 |
| absent | 656 |

Name collisions: official `reverse` (Go linked-list exercise) ≠ local `ascii-art/reverse`; official `security` (JS exercise) ≠ local `forum/security`; `java/checkpoints/digitlen` and `java/checkpoints/strlen` ≠ the Go Piscine tasks.

**Absent / collision review queue (heuristic `candidate_group`, NOT certified omissions):** Go exercises 182 (largely exam/checkpoint program tasks such as `displaya`, `rot13`, `printalt`), JS exercises 147 (official `js/` or `dom/` tests exist), DevOps subjects 90 + DevOps projects 6, Java Piscine 65 + Java checkpoints 45 + Java projects 11 + Java raids 3, Rust exercises 43 (checkpoint-style), AI.GO 22 + 1 project, top-level projects with official audits 15, Cybersecurity projects 8, shell 4, Gaming 1, unresolved 17.

**Highest-value project-level gaps** (official audit present, no local copy): `chaikin`, `road_intersection`, `drawing`, `clonernews`, `sortable`, `tron`, `crossword`, `ephemeris`, `my-ls`, `carbon-copy`, `git`, `free-project`, raids `quad`, `quadchecker`, `sudoku`; Cybersecurity `defuse`, `escalator`, `hidden-bytes`, `merge`, `osint-master`, `pentest-kit`, `ransomware-lab`, `vuln-hunter`; DevOps `backup_manager`, `cloud-kube`, `cloud-press`, `crud-master-py`, `easy-cloud`, `road-to-dofd`; `gaming/2-5-d-adventure`; `AI.GO/robots-harmony`.

**Scope decisions still needed:** whether Java (124 roots), DevOps scripting (96) and AI.GO (23) are separate Piscines to add, and whether Go/Rust exam and checkpoint pools belong in quests or a separate exam bank. Each item still needs individual source review before recovery; do not infer Galaxy membership from this inventory.

### Recovery batch — 25 audited projects and Piscine raids (2026-11-25)

Recovered from pinned `01-edu/public@cf255dd8` with all original files (81 files, each verified against its Git blob SHA): see [`RECOVERED-AUDITED-PROJECTS-2026-11-25.json`](./RECOVERED-AUDITED-PROJECTS-2026-11-25.json) and `scripts/validate_recovered_projects.py` (in CI).

| Placement | Projects |
| --- | --- |
| Go Piscine raids (`00-Piscines/piscine-go/raids/`) | `quad`, `quadchecker`, `sudoku` |
| JS Piscine raids (`00-Piscines/piscine-js/raids/`) | `sortable`, `clonernews`, `crossword`, `tron` (+ exact official `good-practices` for the crossword audit link) |
| Rust Piscine raids (`00-Piscines/piscine-rust/raids/`) | `drawing`, `chaikin`, `road_intersection` |
| Imperative Go | `my-ls` (Quest 01; track now 24 subjects) |
| Cybersecurity | `defuse`, `escalator`, `hidden-bytes`, `merge`, `osint-master`, `pentest-kit`, `ransomware-lab`, `vuln-hunter` |
| Cloud DevOps | `cloud-kube`, `cloud-press`, `easy-cloud`, `crud-master-py`, `road-to-dofd` |
| Video Games | `2-5-d-adventure` |

Raids are group projects kept outside the numbered quests, so required quest counts stay **435**. Editorial guides were added to the 10 raids and `my-ls`; Cybersecurity, Cloud DevOps and Video Games recoveries follow their tracks' current source-only state. `defuse/resources/Fynloski(ON VM ONLY).zip` is a live malware sample and is deliberately **not** stored; the index links the official location.

Deferred to the new-Piscine batch: `carbon-copy`, `ephemeris`, `free-project` (intro web raids with videos, same family as AI.GO), `AI.GO/robots-harmony`, `devops/backup_manager`, `git` (placement unresolved). The inventory's absent queue falls from 656 to **631** by arithmetic (not re-run on a new commit).

### Exam banks (checkpoints) — Go, Rust and JS Piscines (2026-11-25)

Each Piscine now has three parts: numbered quests, an **exam bank** (`exams/`, also called checkpoints) and **raids** (`raids/`). Exam subjects are copied byte-for-byte from `01-edu/public@cf255dd8` with no editorial guide; see [`RECOVERED-EXAM-BANKS-2026-11-25.json`](./RECOVERED-EXAM-BANKS-2026-11-25.json) and `scripts/validate_exam_banks.py` (in CI).

| Bank | Exercises | Files | Membership evidence |
| --- | ---: | ---: | --- |
| `piscine-go/exams/` | 185 + exam rules note `disclaimer` | 226 | Official Go subjects absent from all quests/tracks (by elimination); `disclaimer` is the official exam-rules note |
| `piscine-rust/exams/` | 44 | 75 | Official Rust subjects absent from all quests/tracks (by elimination) |
| `piscine-js/exams/` | 28 | 28 | Official `js-*` subjects in checkpoint format |

`01-edu/public` publishes no exam pool list, so membership is by elimination and not verified Galaxy metadata. `btreeprintroot` (contract inconsistency noted earlier) is in the Go bank as published.

**Absent JS subjects deliberately NOT banked:** Node.js `.mjs` scripts (`verydisco`, `verydisco-forever`, `verydisco-reverso`, `tell-me-how-many`, `tell-me-who`, `tell-me-vip`, `tell-it-cypher`, `friend-support`, `gatecrashers`, `happiness-manager`, `personal-shopper`, `uninvited`) look like a missing JS Piscine **Node.js quest**; beginner story lessons (`hello-there`, `a-new-purpose`, 🌟 exercises…) and video DOM lessons (`skeleton`, `select-and-style`, `the-calling`…) belong to the beginner/AI.GO family for the new-Piscine batch. Shell tasks `explain`, `teacher`, `cl` look like Go Quest 01 material. Stubs (`recursion`, `nested-loops*`, `functions`, `if-methods`, `repeated`, `your-own`, `unavailable`, `firebase-demo`) are out of scope.

### New Piscines — Java, DevOps and AI.GO; Java projects track (2026-11-25)

Built from the hash-verified official archive at `cf255dd8`; every file recorded in [`RECOVERED-NEW-PISCINES-2026-11-25.json`](./RECOVERED-NEW-PISCINES-2026-11-25.json) and checked by `scripts/validate_new_piscines.py` (in CI). All subjects under `subjects/java/`, `subjects/devops/` and `subjects/AI.GO/` are now placed, aliased or linked; none are left over.

| Location | Quests (exercises) | Exam bank | Raids | Other |
| --- | --- | ---: | --- | --- |
| `00-Piscines/piscine-java/` | 6 quests (64): fundamentals, Star OOP series, Adventure inheritance series, collections/streams, files/regex/dates, design patterns | 45 (`java/checkpoints`) | `Jaikin`, `Jart`, `jraffic` | `java/piscine/raids/Jaikin` kept as source variant (differs) |
| `00-Piscines/piscine-devops/` | 6 quests (65): shell/files, permissions/environment, shell logic, jobs, Python fundamentals, Python text/JSON/files | 6 (`*-checkpoint`) | `backup_manager` | `hello_python`, `skip_secrets` source variants; 14 underscore names byte-identical to hyphen names recorded as aliases; `cl-camp3/6/8` identical to Go Quest 01 and linked, not duplicated |
| `00-Piscines/piscine-ai-go/` | 3 quests (22): robot shape (HTML/CSS), robot power (JS basics), robot life (methods/DOM) | none published upstream | `robots-harmony` | — |
| `15-Java/` (new track) | 11 projects from `java/projects` | — | — | — |
| `14-Cloud-DevOps/` | + `serverless`, `road-to-ccp`, `technical-file` | — | — | no official audits |

Quest order is editorial (narrative and dependency cues such as "keep your files from the previous exercise"). **Per-exercise learning guides are not yet written** for these 151 quest exercises; `scripts/validate_curriculum.py` reports them as missing-section warnings. `KNOWN-UPSTREAM-LINK-GAPS.json` records one link already broken in the official statement (`devops/in-back-ground` → `./facts`).

**Still unplaced (needs a decision):** the legacy beginner web/JS family — video DOM lessons (`skeleton`, `select-and-style`, `the-calling`, `class-that`, …, plus `-dom` versions), story JS lessons (`hello-there`, `a-new-purpose`, 🌟 exercises, …) and their raids `carbon-copy`, `ephemeris`, `free-project`; 12 Node.js `.mjs` JS subjects; `git`; shell `explain`, `teacher`, `cl`.

### JS Quest 09 (Node.js) and Legacy Beginner Piscine (2026-11-25)

User decision: a separate Legacy Beginner Piscine, and a Node.js quest in the JS Piscine. Recorded in [`RECOVERED-JS-NODE-AND-LEGACY-2026-11-25.json`](./RECOVERED-JS-NODE-AND-LEGACY-2026-11-25.json); checked by `scripts/validate_new_piscines.py`.

- **`piscine-js/quest-09-nodejs-scripts-files-and-http/`** — 12 official `.mjs` subjects in story order: `verydisco`, `verydisco-forever`, `verydisco-reverso`, `tell-me-how-many` (with original `resources/guests.zip`), `tell-me-who`, `tell-me-vip`, `tell-it-cypher`, `personal-shopper`, `happiness-manager`, `friend-support`, `uninvited`, `gatecrashers`. Each has an editorial guide in the JS Piscine format, so the JS Piscine stays fully enriched (115 exercises).
- **`piscine-js/source-variants/`** — four more official `-dom` versions, source only: `harder-bigger-bolder-stronger-dom`, `keycodes-symphony-dom`, `mouse-trap-dom`, `pick-and-click-dom`.
- **`piscine-legacy-beginner/`** — 9 editorial quests, 98 exercises (getting started, values, objects/arrays, strings, conditions, functions, loops, classes/async, web pages/DOM); raids `carbon-copy`, `ephemeris`, `free-project`; no checkpoints upstream; differing `skeleton-dom`, `select-and-style-dom`, `bring-it-to-life-dom` kept as source variants; identical `class-that-dom`, `nesting-organs-dom`, `the-calling-dom` recorded as aliases. Per-exercise guides not written yet.
- **Out of scope (13):** placeholder stubs `cloning-vs-copying`, `firebase-demo`, `frozen-more-about-mutability`, `functions`, `if-methods`, `nested-loops`, `nested-loops-2`, `nested-loops-3`, `recursion`, `repeated`, `unavailable`, `your-own`, and programme overview `sys`.
- **Held for decision (4):** `cl`, `explain`, `teacher` (shell story continuing Go Quest 01) and `git` (Git Ready project).

### Go Quest 01 additions (2026-11-25)

User decision: shell subjects to Go Quest 01; `git` to the Go Piscine. Recorded in [`RECOVERED-GO-QUEST01-ADDITIONS-2026-11-25.json`](./RECOVERED-GO-QUEST01-ADDITIONS-2026-11-25.json).

- `explain` and `teacher` continue the `now-get-to-work` detective story and are placed right after it (Quest 01 items 5–6), with editorial guides.
- `git` (Git Ready, audited project with original audit) is Quest 01 item 16, after `cl-camp8` and before the first Go programs, with an editorial guide.
- `subjects/cl` turned out to be an **older `cl-camp1` statement** (title `cl-camp1`; creation-date order and `/` in front instead of access-time order and `/` at the end). It is kept as a source variant in `piscine-go/source-variants/cl`, not as a new exercise.
- Go Piscine: 134 quest exercises, all with guides. Only the 13 out-of-scope placeholders/overview remain absent from the official catalog.

### Inventory re-run after all recovery batches (2026-11-25, `master` 509e472)

[`OFFICIAL-SUBJECT-INVENTORY-2026-11-25.json`](./OFFICIAL-SUBJECT-INVENTORY-2026-11-25.json) regenerated against `learning-platform@master` `509e472` (same pinned official commit and tree; all official Markdown re-verified by blob SHA). This replaces the arithmetic residuals above with a measured result.

| Status | Roots |
| --- | ---: |
| present-exact | 1,211 |
| present-adapted | 9 |
| name-collision | 0 |
| absent | 13 |

The 13 absent roots are the recorded out-of-scope stubs and overview pages (`cloning-vs-copying`, `firebase-demo`, `frozen-more-about-mutability`, `functions`, `if-methods`, `nested-loops`, `nested-loops-2`, `nested-loops-3`, `recursion`, `repeated`, `sys`, `unavailable`, `your-own`), all `unresolved`, none with an official audit.

Script fix in this run: `git ls-tree` C-quotes non-ASCII paths, so `subjects/何` (present in Legacy Beginner Quest 05) was silently skipped and reported absent. The script now reads `ls-tree -z` output.

### Official file completeness — every pinned file accounted for (2026-11-25)

The inventory compares subject READMEs only. A file-level check of every present subject found **31 official files with no identical copy** in the repository, plus one exercise that no tool had seen, because its README is misspelled upstream (`samecase/REDME.md`).

| Finding | Files | Action |
| --- | ---: | --- |
| Missing starter assets / data | 21 | Recovered byte-for-byte: `nlp-scraper` BBC CSVs; `chess` server (`Dockerfile`, `go.mod`, `go.sum`, `main.go`); `kaquiz/swagger.yml`; `stock-market` mock data server (9 files, incl. 40.7 MB `sample-stocks.zip`); `web-hack/resources/webhack.zip` (DVWA, GPL, deliberately vulnerable app); `code-keeper.png` |
| `cybersecurity/image-inspector` wrongly counted present | 7 | A **different, newer** project than local `inspector-image`; it shared only one sample image. Recovered as `12-Cybersecurity/image-inspector` (README, audit, 5 images). The inventory no longer treats a shared image as a content match |
| `-dom` variants with local files from the non-DOM version | 2 roots | `pimp-my-style-dom`, `where-do-we-go-dom` added to `piscine-js/source-variants/` |
| Demo fixture standing in for an official file | 1 | Official `movies.json` (16 records) replaces the four-record synthetic fixture in Flutter `movie-list` |
| AI data from `01-edu/Branch-AI` | 3 | Kept: a different official source, pinned in `09-Artificial-Intelligence/SOURCE-MANIFEST.json`; recorded as alternate-source exceptions |
| Live malware samples | 2 | `defuse` and `mal-track` Fynloski ZIPs: never stored; recorded exclusions |
| `samecase` (misspelled `REDME.md`) | 1 | Go program exercise absent from all quests: added to the Go exam bank (now 185), stored as `README.md` with identical bytes |
| Upstream tooling outside any subject | 6 | Prettier guide + images, `Dockerfile`, `package.json`: recorded as infrastructure, not curriculum |

New gate `scripts/validate_official_files.py` (in CI, offline) reads the committed [`OFFICIAL-FILE-MANIFEST-cf255dd8.json`](./OFFICIAL-FILE-MANIFEST-cf255dd8.json) (all 1,968 blobs under `subjects/`: path → SHA, size) and [`OFFICIAL-FILE-EXCEPTIONS.json`](./OFFICIAL-FILE-EXCEPTIONS.json). Result: **1,214 READMEs and 723 other files verified, 31 recorded exceptions, 0 errors** (1,214 + 723 + 31 = 1,968). Any new gap fails CI.

Inventory after this batch: **1,214 present-exact, 6 present-adapted, 13 absent** (out of scope).

### Galaxy placement register (2026-11-26)

New [`GALAXY-PLACEMENT-REGISTER.json`](./GALAXY-PLACEMENT-REGISTER.json) + [`GALAXY-PLACEMENT-REGISTER.md`](./GALAXY-PLACEMENT-REGISTER.md) answer the release-checklist item *"Galaxy placement is verified or explicitly marked as reconstructed"* for **all 27 units** (15 tracks + 12 Piscines).

Result: **0 verified, 3 partially-evidenced, 24 reconstructed.** No authoritative Galaxy export has been obtained, so nothing claims official placement. Four tracks (`11-Mobile-and-Applications`, `12-Cybersecurity`, `13-Blockchain-and-Crypto`, `14-Cloud-DevOps`) previously had **no** placement statement at all; they now do.

Seven **dependency edges** are recorded, each quoted verbatim from an official statement (e.g. `widget-factory` → `zombie-ai`, the `crud-master` → `play-with-containers` → `orchestrator` → `cloud-design` chain, `buy-01` → `buy-02` → `nexus`, `travel-plan` → `lets-travel`). These prove content prerequisites between two subjects only — **not** Galaxy unlock edges.

`scripts/validate_galaxy_placement.py` (in CI) enforces the separation of evidence from inference: every unit must have a record with declared status, evidence classes and notes; **no unit may claim `verified` while no authoritative export is recorded**; and every edge quote must still occur in one of the two statements, so a fabricated edge fails the build. Both guardrails were negative-tested.

### AI Branch-AI archive removed; `argsort` reclassified (2026-11-26)

The owner deleted the two archived copies inside the AI Piscine —
`00-Piscines/piscine-ai/_older-version-Branch-AI-repo` and `00-Piscines/piscine-ai/archived-branch-ai`
(245 files). The AI Piscine's own five quests (21 exercises) and the `09-Artificial-Intelligence`
track (22 projects) are untouched.

Reconciliation after the removal:

| Status | Before | After |
| --- | ---: | ---: |
| present-exact | 1,214 | **1,213** |
| present-adapted | 6 | 6 |
| absent (classified stubs) | 13 | **14** |

The one changed root is `subjects/argsort`, and it is **not** a real coverage loss. Its official
`README.md` is **1 byte** — a single newline — with no audit, so it carries no instructions. It had only
ever registered as `present-exact` because a 1-byte newline is a byte prefix of many files; the five
"matches" were in the deleted archive and were artifacts. It is now classified in
`OFFICIAL-FILE-EXCEPTIONS.json` alongside the other empty upstream stubs.

**Both matchers were hardened** so this class of false match cannot recur: an official README shorter than
32 bytes can no longer satisfy a prefix match in either `scripts/validate_official_files.py` or
`scripts/inventory_official_catalog.py`; such stubs must be classified explicitly. Negative-tested —
removing `argsort`'s exception now fails the build instead of passing silently. Only four official READMEs
are that small, and the other three (`firebase-demo`, `nested-loops`, `recursion`) were already classified.

Two entries in `KNOWN-RELATIVE-LINK-GAPS.json` whose source files were deleted are removed (38 → 36).

## Mandatory procedure for every future track

1. **Pin upstream first.** Record `01-edu/public` commit SHA and obtain a complete recursive tree inventory (`git ls-tree -r --name-only <sha> subjects/` from a trusted checked-out clone, or an equivalent first-party GitHub Git Trees API export). If the endpoint is truncated, paginate or use a full clone; never claim completeness from a partial response.
2. **Build the subject roster.** Identify canonical project roots containing `README.md`, nested subprojects, standalone piscine tasks, audits, data directories, sample-only assets, and shared documentation. Only classify an item as an exercise/project when its source evidence supports this. `audit/`, `data/`, fixtures and extension folders are not automatically independent Galaxy nodes.
3. **Inventory the working branch.** Use a recursive tree listing pinned to the current feature branch, not only existing `INDEX.md` tables. Map official source paths to actual curriculum paths, including renamed folders, moved quests and known aliases. Preserve original slugs in the mapping.
4. **Classify each diff explicitly**: `present-exact`, `present-adapted`, `missing-confirmed`, `alias-needs-verification`, `asset-or-reference-only`, `out-of-scope` or `unresolved`. Never infer `missing-confirmed` just by subtracting planning counts. Clearly distinguish official public existence from official Galaxy membership.
5. **Recover confirmed missing projects in the relevant track.** Copy authentic statement, canonical audit, source images, data and relative support files. Keep source bytes reproducible, record upstream blob SHAs and commit IDs, and separately append prerequisites, Skills/Tech Stack/Concepts, exercise outcomes and authoritative learning resources. For large binaries, use verified original links and clearly document whether they are bundled or external.
6. **Respect educational sequencing.** Use the supplied Galaxy screenshot to identify visible group and approximate order. Only assert exact unlock conditions when a first-party dependency source is available. Update QUESTS/INDEX, all links, count ledgers and validation gates atomically when adding a project.
7. **Verify and report.** Run local/CI preservation checks for copied originals, audits, assets, links and navigation; record missing URL/asset/assessor blockers. Update this register and `curriculum/AGENT.md` after **every** implementation batch. Work exclusively on the feature branch; do not merge `master` without instruction.

### Repeatable comparison commands (after both trees are available)

```bash
# Inside a clone of the official upstream repository:
git rev-parse HEAD
git ls-tree -r --name-only HEAD subjects/ > official-subject-files.txt

# Inside a clone of the working learning-platform repository:
git checkout feat/piscine-progressive-quests
git rev-parse HEAD
git ls-tree -r --name-only HEAD curriculum/ > reconstructed-curriculum-files.txt
```

**Caution:** A naive file-path `comm` diff is not a project-level comparison because curriculum directories are reorganized. First extract canonical subject root/slugs and apply a verified upstream-to-curriculum path map; separately detect assets and cross-track duplicates.

## Current evidence and reconciliation queue

| Area | Verified observation | Status / next action |
| --- | --- | --- |
| Go Piscine | 131 indexed Go exercises; 13 recovered original subjects | Continue missing-source and alias classification |
| Imperative Go | Six parents and 17 extensions = 23 verified local projects; historical `62` planning number is not a verified named subject list | Compare exact upstream slugs before asserting any omitted subjects |
| Architecture Rust | Eight verified local project subjects; older `20` planning figure is unverified | Complete official roster reconciliation |
| Architecture Outer Branch | Four first-party verified projects (`wget`, `system-monitor`, `corewar`, `zappy`); `14` is unverified as a named count | Obtain authoritative Galaxy node roster/edges |
| Video Games | Ten verified local statement/audit pairs; ten named nodes visible in supplied Galaxy screenshot; source origin of exact local bytes not yet matched to official upstream | Locate source archive, enumerate other upstream game subjects and compare to working-tree aliases |
| Rust Piscine | **102** indexed Rust exercises after thirteen source-backed restorations; **430** across eight Piscines | Continue authentic source discovery and source-asset checks |
| JavaScript Piscine | **103** indexed required JS exercises (three algorithms + two DOM restorations); **435** total across eight Piscines; four additional official DOM source versions retained as optional originals | Continue classification without counting alternate variants as additional mandatory Galaxy nodes |
| All remaining paths | Existing category counts are planning estimates | Perform first-party source inventory as each path is opened |

## Project-by-project addition ledger

| Official subject slug | Official source commit and blob | Existing reconstructed path | Classification | Recovery commit | Audit and assets validated |
| --- | --- | --- | --- | --- | --- |
| `lalgebra_scalar` | See Rust Piscine restoration handoff in `AGENT.md`; reconfirm pinned source during global sweep | `00-Piscines/piscine-rust/` (see quest index) | Previously missing; restored | Refer to existing restoration history | Structure documented; full semantic provenance audit still open |
| `btreeapplypreorder` | `01-edu/public@cf255dd8`; blob `5c9f154a` | `00-Piscines/piscine-go/quest-05-linked-lists-and-trees/btreeapplypreorder` | missing-confirmed; restored | `946820d` | Original prefix protected; conventional public audit path not found |
| `btreeapplypostorder` | `01-edu/public@cf255dd8`; blob `4c5f6121` | `00-Piscines/piscine-go/quest-05-linked-lists-and-trees/btreeapplypostorder` | missing-confirmed; restored | `6726ddb` | Original prefix protected; conventional public audit path not found |
| `btreesearchitem` | `01-edu/public@cf255dd8`; blob `a364f57a` | `00-Piscines/piscine-go/quest-05-linked-lists-and-trees/btreesearchitem` | missing-confirmed; restored | `feb0ff1` | Original prefix protected; conventional public audit path not found |
| `alphacount` | `cf255dd8`; `03647742` | Go Quest 03 / alphacount | missing-confirmed; restored | `a880bd2` | Original README, no original audit directory |
| `checknumber` | `cf255dd8`; `573cb683` | Go Quest 03 / checknumber | missing-confirmed; restored | `fe94c4f` | Original README + main.go |
| `countalpha` | `cf255dd8`; `84e60060` | Go Quest 03 / countalpha | missing-confirmed; restored | `4dcb8c6` | Original README + main.go; overlaps alphacount in topic |
| `countcharacter` | `cf255dd8`; `24f5c6c9` | Go Quest 03 / countcharacter | missing-confirmed; restored | `0a77e8b` | Original README + main.go |
| `cameltosnakecase` | `cf255dd8`; `a89d85d1` | Go Quest 03 / cameltosnakecase | missing-confirmed; restored | `16c7af9` | Original README + main.go |
| `addfront` | `cf255dd8`; `93bccde8` | Go Quest 04 / addfront | missing-confirmed; restored | `d9181bb` | Original README, no original audit directory |
| `countnegative` | `cf255dd8`; `ceefe0d0` | Go Quest 04 / countnegative | missing-confirmed; restored | `a5a73a1` | Original README, no original audit directory |
| `chunk` | `cf255dd8`; `7a05a106` | Go Quest 04 / chunk | missing-confirmed; restored | `e07a9b2` | Original README + main.go |
| `digitlen` | `cf255dd8`; `f8d3acaa` | Go Quest 06 / digitlen | missing-confirmed; restored | `c84150b` | Original README + main.go |
| `canjump` | `cf255dd8`; `604d584a` | Go Quest 06 / canjump | missing-confirmed; restored | `fc349e8` | Original README + main.go; exact-step, not maximum-jump |
| `binary_search` | `cf255dd8`; `fb98d17f` | Rust Quest 03 / binary_search | missing-confirmed; restored | `bf28f3b` | Official README, no public audit directory |
| `flat_tree` | `cf255dd8`; `b61ae647` | Rust Quest 03 / flat_tree | missing-confirmed; restored | `95e0f06` | README and original main.rs preserved |
| `is_anagram` | `cf255dd8`; `53375e68` | Rust Quest 03 / is_anagram | missing-confirmed; restored | `04ea83d` | Official README, no public audit directory |
| `insertion_sort` | `cf255dd8`; `d581fa3f` | Rust Quest 03 / insertion_sort | missing-confirmed; restored | `f245adb` | Original README, main.rs and PNG with SHA-verified byte copy |
| `reverse_it` | `cf255dd8`; `4f4e203a` | Rust Quest 03 / reverse_it | missing-confirmed; restored | `2631051` | Original README and main.rs |
| `matrix_multiplication` | `cf255dd8`; `26e9487f` | Rust Quest 03 / matrix_multiplication | missing-confirmed; restored | `ef4968b` | Original README and main.rs; tuple-based Matrix |
| `matrix_display` | `cf255dd8`; `73944e52` | Rust Quest 04 / matrix_display | missing-confirmed; restored | `990c673` | Original README and main.rs; distinct Display-based Matrix |
| `macro_map` | `cf255dd8`; `42fa581f` | Rust Quest 04 / macro_map | missing-confirmed; restored | `810abbc` | Original README; no original main.rs |
| `matrix_determinant` | `cf255dd8`; `37b0a96f` | Rust Quest 03 / matrix_determinant | missing-confirmed; restored | `27d6c33` | Original README, original main.rs and SHA-matched diagram |
| `matrix_transposition_4by3` | `cf255dd8`; `34a18bbd` | Rust Quest 03 / matrix_transposition_4by3 | missing-confirmed; restored | `1386010` | Original README, no support files |
| `slices_to_map` | `cf255dd8`; `7f04ca10` | Rust Quest 03 / slices_to_map | missing-confirmed; restored | `40e60e8` | Original README, no support files |
| `roman_numbers_iter` | `cf255dd8`; `4c9de39d` | Rust Quest 04 / roman_numbers_iter | missing-confirmed; restored | `5a9ddaf` | Original README; prerequisite roman_numbers |
| `step_iterator` | `cf255dd8`; `8da1adae` | Rust Quest 04 / step_iterator | missing-confirmed; restored | `8e4fc2e` | Original README, no support files |
| `js-nested-array-reverser` | `cf255dd8`; `24ed0888` | JS Piscine Quest 02 | missing-confirmed; restored | `384d3bf` | Original README; no audit or assets |
| `js-bubble-sort-analyzer` | `cf255dd8`; `c6a2c934` | JS Piscine Quest 02 | missing-confirmed; restored | `e05a9b3` | Original README; no audit or assets |
| `js-insertion-sort-analyzer` | `cf255dd8`; `39986a54` | JS Piscine Quest 02 | missing-confirmed; restored | `82f1fce` | Original README; no audit or assets |
| `first-words-dom` | `cf255dd8`; `302341a6` | JS Piscine Quest 06 / first-words-dom | missing-confirmed source statement; restored | `62b7c54` | Source-only README; no original audit or runner |
| `action-reaction-dom` | `cf255dd8`; `1dffd1e1` | JS Piscine Quest 06 / action-reaction-dom | missing-confirmed source statement; restored | `167d38d` | Source-only README; no original audit or runner |
| *(remaining 420 unmatched-name candidates from refreshed pre-JS baseline)* | See refreshed pinned diff JSON | — | needs source/alias classification | — | — |

## Completion gate

No path is eligible to be labeled **complete against the public official catalog** until its first-party subject roster, nested extensions, alias mappings, missing-subject recovery log, authentic audit/asset checks and CI status are reconciled to pinned versions. Existing source-preservation and structural checks remain valid within their stated limited scope, but **do not certify inventory completeness**.

**Immediate follow-up:** classify the remaining 424 unmatched-name candidates from the refreshed pre-JS baseline. Audit four official `-dom` alternate source versions against current unsuffixed originals, including original HTML/JS fixtures; see `JS-DOM-VARIANT-RECONCILIATION.md`. Do not equate similar names or strings with authenticated Galaxy alias relationships. Recompute the full tree snapshot after larger batches.
