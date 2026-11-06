# Architecture Outer Branch — Questions requiring official curriculum/assessor authority

**Evidence reviewed:** 2026-11-06. This is a **ready-to-submit clarification package**, not an official answer or an assertion that anyone at 01edu has reviewed it. Do not implement guessed answers as mandatory assessment requirements.

## 1. Core War: supplied playground paths versus canonical audit

- **Current source:** [original Core War subject](https://github.com/01-edu/public/tree/master/subjects/corewar), [canonical audit](https://github.com/01-edu/public/blob/master/subjects/corewar/audit/README.md), restored `corewar/data/playground.zip`, original Git SHA `65d289b6497570705cad162fd236108b62f896b3`.
- **Historical change evidence:** [official commit `100a80d`](https://github.com/01-edu/public/commit/100a80d975227e8b5d41e0550f051ade075abf28) adds the playground and links it from the audit. Earlier [official commit `2786c22`](https://github.com/01-edu/public/commit/2786c22153d1a2ec94e3247e7f613dd3735bbed3) explicitly says playground links were not supposed to work yet. These commits establish provenance of the archive, **not** a later assessor ruling about the filenames.
- **Exact ZIP inspection:** **60 entries, 56 files**, **no `players_src/valid/` subtree**, **no file named `ameba.s`**. The archive **does include** `playground/asm_ref`, `playground/vm_ref`, `playground/players_src/crab.s`, `empty_player.s`, many `pierino*.s`, **seven** invalid test files (six `.s` and one `.k`) under `players_src/invalid/`, and one `players_src/specials/*.s` file. The source README has an **illustrative inline ameba assembly program**, not an independent signed/verified `ameba.s` fixture.
- **Original audit expectation:** Compile all invalid test programs in `players_src/invalid`; compile all valid examples in `players_src/valid` and compare byte-for-byte with `asm_ref`; compile learner champion and `ameba.s`, run twice on `vm_ref`, reverse player order and verify wins.

**Exact questions for the 01edu content/assessment maintainers:**

1. Should all non-`invalid/` sample `.s` files in `playground/players_src/` be treated as the intended **valid input set**? Does `specials/pierino_r_out_of_range.s` count as valid or as an extra negative test?
2. Is `ameba.s` intentionally expected to be **created by the learner/assessor from the source README's sample code**, or is an additional official fixture supposed to be distributed? If the latter, what authoritative repository path/commit identifies its bytes?
3. Is `playground/asm_ref` / `vm_ref` the **only official reference** for cross-comparison, and what environment/runtime is supported for running those binaries safely?

**Interim acceptance:** The valid/invalid test mapping and ameba provenance remain **unresolved**. Do not invent `players_src/valid` or an official `ameba.s` in the repository. Learners may use locally authored synthetic tests, distinctly labeled **nonofficial**, until a maintainer responds.

## 2. Zappy: level 1→2 ritual participant contradiction

- **Current source:** [original Zappy statement](https://github.com/01-edu/public/blob/master/subjects/zappy/README.md), [canonical peer audit](https://github.com/01-edu/public/blob/master/subjects/zappy/audit/README.md).
- **Prose rule:** Enchantment cannot start until **two or more players** are on the same square; if all but one die, the ritual must restart.
- **Same statement's level table:** **Level 1→2 needs one player and one jade**, while 2→3 needs two players and additional stones.
- **Audit:** Reviewers are told to check whether the implementation follows **the table**; this does not independently resolve the conflicting prerequisite in the prose.
- **Historical commits:** [Zappy statement revision `5bb3cf7`](https://github.com/01-edu/public/commit/5bb3cf72f249eff797b6468dacd783d7fa821493) and [clarification `fa28c2e`](https://github.com/01-edu/public/commit/fa28c2e03de8b10d0bc4d8430a4722559d6008d7) were checked. Neither constitutes an authenticated ruling choosing one versus two players for level 1→2.

**Exact question for maintainers:**

> For an otherwise valid level-1 player alone on a square with one jade and sufficient resources, should the server accept `incantation` and advance that player to level 2? The source table says **yes (one player)**, while the prose says **no (two-player minimum)**. Please confirm the authoritative exception, if any, and whether the audit should explicitly test single-player level 1→2 evolution.

**Interim acceptance:** Both possible behaviors must be documented as a **disputed requirement**. Do not hard-code a single interpretation as an *officially confirmed* rule in learning guides or validation scripts before maintainer clarification.

## 3. Galaxy: exact branch node identities, edges and historical count 14

Confirmed: four subject identities `corewar`, `system-monitor`, `wget`, `zappy` match source/audit files in official `01-edu/public`. The user-supplied historical planning count **14** and the original screenshot are not equivalent to a machine-readable official unlock graph. Public `01-edu/graph` contains a graph UI renderer, not the official curriculum path graph. The uncertain screenshot label `aget` and `make-your-own` cannot authenticate a subject identity or edge.

**Exact request to 01edu curriculum/Galaxy administrator:**

> Please provide a versioned export or first-party endpoint for the Architecture Outer Branch **Galaxy curriculum nodes and prerequisite edges**. For each node, please include `node_id`, `title`, `source_subject_slug`, `curriculum_branch_id`, `prerequisite_node_ids`, `unlock_conditions`, and the `revision/version` of the graph. Please confirm whether this branch contains **14 independent project nodes**, whether `wget`, `corewar`, `system-monitor`, and `zappy` map directly to nodes, and whether the screenshot's `aget` and `make-your-own` labels correspond to separate subjects or renamed/cross-track nodes.

**Verification on receipt:** Pin original export URL, timestamp, commit/version and content digest; map every named node to official source paths; separate nested optional exercises from primary nodes; compare edges to source-explicit dependencies; document discrepancies; only then publish a **verified official** branch count and unlock sequence.

## Responsible scope

No official maintainer has answered these questions in this batch. The artifacts above are **questions and reproducible evidence**, not permission to alter 01edu official statements, audits or curriculum semantics. Original source bytes and source-hash CI remain untouched. [Source/audit matrix](./AUDIT-TRACEABILITY.md) and [Galaxy review](./GALAXY-EVIDENCE.md) provide related analysis.
