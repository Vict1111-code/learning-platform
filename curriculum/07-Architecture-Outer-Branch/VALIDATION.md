# Architecture Outer Branch — Original source and audit validation

**Review date:** 2026-11-06  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Four exact-upstream project statement/audit pairs and their supporting assets confirmed; four learning supplements appended. CI and live external resources require separate verification.

| Project | Original README SHA-1 | Canonical audit SHA-1 |
| --- | --- | --- |
| Core War | `2196a46ead751cbe7b739408d4ef44685460d5cd` | `54830f2c365e2f4940b4596d50a8b88d0ac8c031` |
| System Monitor | `98f2444749ea26ff7afdf5b18394382e9e0460a7` | `f984c416b528a897cfb5715d02ee6a2a5f252e8f` |
| wget | `a4365b623351e0fe522901063019e896d6cdb96e` | `72bccfe99126c930282c2236f43c681f372ba19f` |
| Zappy | `1b3acefab96c250d02bd59af57f4e174e7113eba` | `083f7c53ec471bb495ccb08f2a95d88f3c33a7eb` |

**Source comparison:** Direct fetches of official `01-edu/public@master/subjects/[name]` and reconstructed project files confirmed **8/8 original README/audit exact matches** before enrichment. After enrichment, all **four original README prefixes** were directly compared against upstream and remained exact; each has precisely one marked reconstruction guide and all **six mandatory guide headings**.

**Supporting files:** The five original local assets in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) are `corewar/data/config.md`, `system-monitor/{mem,network,system}.gif` and `zappy/sound.png`. Their original Git hashes are pinned for ongoing checks.

## Source-specific acceptance

Core War requires distinct assembler and VM binaries, big-endian byte format, deterministic cycles, champion parsing and reference-comparison audit. System Monitor requires modifying the C++/SDL2/ImGui starter rather than inventing a replacement GUI. wget includes progress, bounded download rates, background logging, concurrent `-i` and site mirroring. Zappy requires TCP server, autonomous clients and a graphics client, with timing, evolution and resource-scarcity semantics.

## Outstanding checks

1. Wire a strict script/CI gate to verify exact original README prefixes, canonical audits, original asset hashes, complete guide headings and correct new relative links.
2. Inventory and check live learning/resource URLs; inspect original starter archives as **data only** with bounded downloads.
3. Inspect original Core War playground/champion paths; do not pretend absent referenced files exist or certify binary comparisons without the official fixtures.
4. Verify official Galaxy node order and historical planning count **14** from authoritative graph evidence.

No learner-written programs were compiled, executed or graded. This is **curriculum-source integrity and instruction enhancement**, not an assessment pass.

## Automated source validation and official Core War playground recovery — 2026-11-06

**Confirmed source baseline:** All **four** reconstructed parent README original prefixes exactly match the original `01-edu/public@master` statements; their **four original peer audits** are unchanged. The other original assets—`corewar/data/config.md`, three System Monitor GIFs and `zappy/sound.png`—were separately cross-checked against the upstream original directory SHA metadata.

### CI acceptance

- Created `scripts/validate_architecture_outer.py` to guard the exact **four-subject roster**, original statement and audit Git blob IDs, an exact **six-file original asset roster**, a single editorial guide boundary and the six required learning-guide sections. New editorial/track local-link errors fail CI; original archived statement/audit links are inspected as warnings only.
- Created `scripts/test_architecture_outer_validators.py` with **15** synthetic checks: correct root, clean fixture, original/audit tampering, System Monitor GIF modification, Core War config and playground loss, roster substitutions, missing guide/heading, broken guide/navigation links and permissible editorial-only edits.
- Initial [CI 42228971963](https://github.com/Vict1111-code/learning-platform/actions/runs/42228971963) failed due to two test expectations not retaining a leading `./` in validator error wording; fixed the tests (commit `6938087`) without changing official sources. [CI run 42229106714](https://github.com/Vict1111-code/learning-platform/actions/runs/42229106714) then **passed**.
- Added safe archive verifier `scripts/inspect_corewar_playground.py` and **four** additional ZIP inspection regression tests in `scripts/test_corewar_playground.py`. Wired both into the curriculum workflow. [Run 42229809563](https://github.com/Vict1111-code/learning-platform/actions/runs/42229809563) **passed**, reporting **15 outer-branch source tests passed**, **4 ZIP-safety tests passed**, and **source gate 4 statements, 4 audits, 6 assets; 0 errors and 0 historical-link warnings**. Previous configured curriculum validations also passed.

### Recovered original Core War fixture archive

The official repository contains `subjects/corewar/data/playground.zip`, which was missing from the reconstructed folder. A restricted [GitHub Actions restoration](https://github.com/Vict1111-code/learning-platform/actions/runs/42229441305) downloaded it with an exact size and `git hash-object` check before committing; destination source hash matches the original.

| Property | Verified value |
| --- | --- |
| Compressed size | **2,129,895 bytes** |
| Official Git blob SHA | `65d289b6497570705cad162fd236108b62f896b3` |
| SHA-256 | `6375eb8212f1d9b26fa75fe73114fe5cbe0ad95285656fdafa27f5ed583c2aed` |
| ZIP entries | **60** |
| Expanded size | **8,844,209 bytes** |
| ZIP CRC and format | **Passed** |
| Unsafe relative paths or symlinks | **None flagged** |

The archive contains `playground/asm_ref`, `playground/vm_ref`, `playground/players_src/`, invalid sample players, `Dockerfile` and its README. **No files were extracted and no source code or reference binaries were executed**. [COREWAR-PLAYGROUND-MANIFEST.json](./COREWAR-PLAYGROUND-MANIFEST.json) records the evidence and limitations.

The original Core War audit refers to `players_src/valid` and an `ameba.s` opponent; the recovered playground contains many top-level sample players and a `players_src/invalid` subtree, but the `valid` directory and `ameba.s` were **not confirmed** as matching file paths in the ZIP listing. These are source-to-audit path ambiguities, not grounds to fabricate official fixtures or claim a student implementation passed the audit.

### Remaining quality gates

1. **Live link and starter resource checks:** Confirm network availability and inert archive integrity of the supplied System Monitor C++/Dear ImGui ZIP and other original external resource URLs.
2. **Deep source/audit comparison:** Review four project peer-audit semantics, including Zappy's one-versus-two player ritual inconsistency, host-specific System Monitor thermal sensor path and historical wget sample URLs.
3. **Galaxy placement:** Historical planning count **14**, old `make-your-own` note, ambiguous `aget` label, and actual official unlock edges require authoritative named node/edge data. **Four original parent projects** are verified; do not invent ten further projects.
4. **Runtime limits:** Source/ZIP CRC and CI checks are documentation/source integrity verification only. No learner assembler, VM, wget, monitor, AI client/server or GUI was built, run or graded.

## Live resources, complete semantic comparison and official Galaxy investigation — 2026-11-06

**This section supersedes the earlier live-link/semantic-review TODO wording above.** The original statement and audit files remain unchanged; the source-integrity validator protects the exact four parent pairs and six supplied source assets.

### System Monitor source ZIP — live and inert verification

The [network-enabled audit run 42231534600](https://github.com/Vict1111-code/learning-platform/actions/runs/42231534600) downloaded `https://assets.01-edu.org/system-monitor/system-monitor.zip` and confirmed **676,510 compressed bytes**, SHA-256 `e9b9ec84c1d390e152f28149b12bfdde07738dc87750b1820bac00bbacbb4faf`, **30 entries**, **2,874,412 expanded bytes**, valid ZIP CRC, and **no flagged unsafe paths or symlinks**. Original starter components include `main.cpp`, `system.cpp`, `network.cpp`, `mem.cpp`, `header.h`, `Makefile`, Dear ImGui source, SDL backend and OpenGL support. **No archive was extracted or executed.** A successful static ZIP validation is *not* C++ build or runtime GUI confirmation.

[RESOURCE-VALIDATION.json](./RESOURCE-VALIDATION.json) saves the verified bytes/fingerprint, link outcomes and access limitations. The full per-URL live JSON is retained as a 30-day GitHub Actions artifact by `.github/workflows/audit-architecture-outer-resources.yml`.

### External learning URLs: authoritative result of refined classifier

The four original statements/audits and four appended learning guides contain **38 distinct web URL strings**. Following an initial raw-extraction pass that counted one trailing `)?` as part of a Markdown URL, the auditor normalized that URL correctly and identified original illustrative domains without probing them remotely.

| Classification | Count | Meaning |
| --- | ---: | --- |
| Public HTTP reachable | **35** | HEAD or bounded range GET succeeded at audit time |
| Original source placeholders | **2** | `link_of_your_choice.com` and `some_url.ogr` are **examples**, not broken resources |
| Restricted by destination | **1** | The original Quora article returned HTTP 403; link content was **not** independently accessible |
| Confirmed broken public URLs | **0** | No URL among the actual public targets returned a confirmed 404/network failure in the refined run |

The refined [GitHub Actions run 42231534600](https://github.com/Vict1111-code/learning-platform/actions/runs/42231534600) **passed**. A 403 is reported as **access-restricted**, not as verified content. Subsequent [run 42231858872](https://github.com/Vict1111-code/learning-platform/actions/runs/42231858872) also **passed** on the newly committed traceability document. The historical example URLs were not rewritten inside the canonical original specifications.

The resource-audit script `scripts/audit_architecture_outer_resources.py` and **eleven** synthetic resource inspector tests `scripts/test_architecture_outer_resources.py` provide offline provenance/normalization checks, limited live network probes, source-versus-editorial URL classification, localhost/placeholder suppression and safe in-memory ZIP inspection. Both are included in regular curriculum CI; the dedicated network-enabled workflow retains the full live report.

### Source statement versus peer-audit semantic review

[AUDIT-TRACEABILITY.md](./AUDIT-TRACEABILITY.md) records **40 distinct requirement areas** across wget, System Monitor, Core War and Zappy, categorized as explicit original audit checks, partially covered checks, source-only requirements and portability/conflict cases. It preserves all original statement/audit bytes. Important examples:

- **wget:** Reference checks cover one-file download/progress, `-O/-P/-B/-i/--rate-limit` and mirroring; audit uses `--reject` while statement also describes `-R`. Preserve both spellings as a compatibility question, not proof one flag is optional.
- **System Monitor:** Original audit compares live statistics to `who`, `top`, `free`, `/proc/net/dev`, `ifconfig` and an IBM-specific thermal sensor. The last two commands/paths are not portable; alternate modern comparisons are editorial recommendations only.
- **Core War:** Original audit compares assembler output to `asm_ref` and executes the learner champion against ameba, but the restored source ZIP listing does not confirm the exact named `players_src/valid` and `ameba.s` paths. Original built-in ameba **source example** is not an independently authenticated external sample file; runnable audit parity still needs assessor path clarification.
- **Zappy:** Source has a real conflict: first ritual participant table says **one** for level 1→2, while prose says **two or more** are needed to begin an enchantment. The original audit tests the source table, and invokes HTTP-oriented `siege` against a raw TCP game server; local protocol-specific testing is more diagnostically meaningful, but does not replace the official audit.

No learner program has been compiled, trained, executed or evaluated in this review. The matrix is a **source-to-audit analysis**, not an assessor report.

### Official Galaxy evidence, and remaining uncertainty

[GALAXY-EVIDENCE.md](./GALAXY-EVIDENCE.md) records exact verified source identities for the four subjects, the old visual-label ambiguity `aget`/wget, and the unconfirmed map label `make-your-own`. Inspection of the official `01-edu/public/subjects` listing confirmed these four original source directories but **no literal `make-your-own` subject**; `subjects/your-own` is an unrelated JavaScript reduce/filter/map exercise. The public `01-edu/graph` repository contains SVG graph rendering code and **not** a versioned Galaxy curriculum node/edge export.

Therefore the older project-planning total **14** and exact unlock dependencies are **not verified**; the four-project order is editorial. Do not create ten unsupported placeholders to force the count or treat the teaching path as a Galaxy rule. To close this gate, obtain a first-party export identifying canonical node IDs, titles, source paths and predecessor/unlock edges.

**Overall status:** All **four parent source/audit pairs** and **six local source assets** preserved; two original ZIP archives (Core War and System Monitor) byte-level checked without execution; **35 accessible external URLs**, **two placeholders**, **one access-restricted**; four semantic audit comparisons documented; official Galaxy graph export still unavailable. The remaining tasks are assessor-specific ambiguities, current runtime compatibility and official Galaxy unlock evidence—not unexplained loss of original source documents.

## Follow-up: authenticated source history, exact fixture paths and assessor escalation — 2026-11-06

The three remaining acceptance questions were investigated against the original upstream repository, its published history and the byte-verified local Core War playground ZIP. **Two evidence mismatches are now conclusively characterized; none received an official assessor ruling. The official Galaxy export remains unavailable.**

### Original Core War playground content now enumerated

Added deterministic read-only `scripts/audit_architecture_outer_open_questions.py` and two synthetic fixture/path regression tests in `scripts/test_architecture_outer_open_questions.py`, integrated into `.github/workflows/validate-curriculum.yml`. [Runner 42235006205](https://github.com/Vict1111-code/learning-platform/actions/runs/42235006205) **passed** and reported **56 actual file entries in the 60-entry archive**, including `playground/asm_ref`, `playground/vm_ref`, many `playground/players_src/*.s` sample programs and **seven files** under `playground/players_src/invalid/` (six `.s` and one `.k`). The ZIP contains **no directory contents matching `playground/players_src/valid/`** and **no `ameba.s`**. These absences were previously unconfirmed; they are now **source-archive-verified**.

Original audit text definitely references `players_src/valid` and `ameba.s`. The original README contains embedded ameba example code but not a separately supplied `ameba.s`. [Official Core War addition commit](https://github.com/01-edu/public/commit/100a80d975227e8b5d41e0550f051ade075abf28) confirms this is the genuine source-provided playground ZIP, not a substitute. However, this commit does **not** prescribe which top-level sample programs should count as valid, nor whether the assessor creates `ameba.s` from the README. **Assessor clarification required.** No provided binary was extracted or executed.

### Zappy first incantation remains contradictory, now checked automatically

The evidence script and actual CI log capture the original first ritual resource-table row:

`|  1-2  |         1         |  1   |    0    |   0   |    0     |   0    |    0     |`

This requires **one player and one jade** for level 1→2. The original same-document prose requires **two or more players** to begin enchantment, while the canonical audit asks reviewers to follow the **table**. An inspection of first-party Zappy source revision history and repository issue/commit search found no authenticated rule choosing one over the other. **No official resolution was obtained.** A precise single-player test case and request for an official ruling appear in [ASSESSOR-CLARIFICATIONS.md](./ASSESSOR-CLARIFICATIONS.md). Do not silently hardcode a guessed official interpretation.

### Official Galaxy graph status

Four source slugs remain verified, but a named and versioned first-party Galaxy **node/edge/unlock graph export was not located** in the inspected public source/history/graph-renderer repositories. The `01-edu/graph` repository is a generic renderer and does not define a course unlock graph. The historic **14** count and exact unlock edges therefore remain unverified and **must not be reported as resolved**. The required fields and reproducible verification method are in [GALAXY-EVIDENCE.md](./GALAXY-EVIDENCE.md) and the assessor package.

### Recorded evidence and current status

- [OPEN-QUESTIONS-EVIDENCE.json](./OPEN-QUESTIONS-EVIDENCE.json) records precise confirmed observations and **explicit null/unresolved Galaxy metadata**.
- [ASSESSOR-CLARIFICATIONS.md](./ASSESSOR-CLARIFICATIONS.md) provides three ready-to-submit, evidence-backed questions for a genuine 01edu content maintainer or Galaxy administrator. **This document has not been sent to any external assessor.**
- [AUDIT-TRACEABILITY.md](./AUDIT-TRACEABILITY.md) now records the exact ZIP file list findings and first ritual table contradiction. Original source statements and audits remain SHA protected.
- The new read-only script and synthetic tests run in GitHub Actions. Previous runner `42235006205` and updated-source-doc run `42235707984` **passed**; verify final latest workflow separately.

**Remaining external dependency:** Receive first-party written clarification (or signed/committed source change) for Core War valid-file arrangement, ameba source provenance and Zappy level 1→2 rules, and a versioned Galaxy export with node IDs, slugs, predecessor edges and revision. Without those external artifacts, further confident claims would be fabrication. No student implementations were built or graded.

