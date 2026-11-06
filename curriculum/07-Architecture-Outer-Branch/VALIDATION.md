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

