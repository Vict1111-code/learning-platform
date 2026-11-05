# Inner Ring — Galaxy placement evidence review

**Review date:** 2026-11-05  
**Decision:** Current five-parent editorial quest progression is retained. **Official Galaxy unlock order and the historical estimated count of 22 remain unverified.**

## Evidence hierarchy

| Evidence | What was independently checked | What it establishes | What it does **not** establish |
| --- | --- | --- | --- |
| [Official 01edu public source](https://github.com/01-edu/public/tree/master/subjects) | Canonical README/audit blob SHAs for five projects and eleven Tetris fixture READMEs, recorded in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) | The **five** parent project names and their **eleven** fixture documents are authentic original content | Official Galaxy positions, mandatory edge/unlock rules or a track count of 22 |
| [Current reconstructed directory](./INDEX.md) | Five parent folders with audit and eleven Tetris test-input folders | Exactly **5** locally source-confirmed independent project subjects; **11** nested test inputs | That the old planning number 22 requires creating six unidentified tasks |
| [Original subject instructions](./AUDIT-MATRIX.md) | Each project's own language, technical contracts, and original audit acceptance cases | The project-specific skill requirements and grading boundaries | A strict dependency chain among My LS, Net Cat, Push Swap, Tetris and ATM |
| [Public community project catalog](https://github.com/makcimerrr/api-01-edu-zone01rouen/blob/main/src/services/projects.ts) | `additionalProjects` includes `Tetris-Optimizer`, `ATM-Management-System`, `Push-Swap`, `My-LS-1`, `Net-Cat` in proximity | Independent **secondary corroboration** that all five occur in an 01edu-related project list | Original 01edu authority, curricular level, Galaxy graph topology, prerequisites, or placement of missing names |
| Historic project plan / user-supplied Galaxy screenshot | Planning label **Inner Ring**, historical target **22**; screenshot was previously used to sort across the project | Project intent and intended teaching taxonomy | Machine-readable nodes or edges; counted subjects cannot be reconstructed from a figure without verified names |

## Source-grounded project roles

| Current parent | Confirmed implementation language | Skills and role | Prerequisite grade |
| --- | --- | --- | --- |
| [My LS 1](./my-ls-1/README.md) | Go | Unix file metadata and CLI implementation | Imperative-Go knowledge is helpful; no explicit dependency on the other four |
| [Net Cat](./net-cat/README.md) | Go | TCP server and concurrent group chat | Go concurrency preparation; no source-explicit My LS predecessor |
| [Push Swap](./push-swap/README.md) | Go | Stack instructions, checker correctness and sorting efficiency | Data structures preparation, no source-explicit Net Cat predecessor |
| [Tetris Optimizer](./tetris-optimizer/README.md) | Go | Tetromino parsing and constrained search | Recursion/backtracking preparation; eleven nested fixtures are tests |
| [ATM Management System](./atm-management-system/README.md) | **C** | Modify supplied C starter, persistent data and business rules | C/toolchain knowledge and the source-provided archive; no source-explicit requirement to complete the four Go projects |

### Why the old count cannot be treated as project truth

The current folder tree contains **5** main subject directories; Tetris contributes **11** additional nested fixture README directories. Those are 16 README folders, but **not 16 graded projects**. The historical estimate **22** could reflect broader Galaxy items, another snapshot of the curriculum, grouping or other material not present in the verified archive. **No authoritative named list of the other alleged 17 projects was found in this review.** Do not infer exactly 6 missing graded projects by subtracting 16 from 22, because 11 of the 16 are fixture folders.

A public community list naming additional unrelated 01edu subjects (such as `Stock-Exchange-Sim`, `Mister-Quiz`, `Shop` or `Netfix`) is **not proof** those subjects belong inside this particular Inner Ring. Moving them based only on their proximity in that list would contaminate the Galaxy mapping.

### Placement and source-preservation decision

Keep the existing five verified parent folders and the eleven immutable fixture folders. Retain the **editorial** teaching sequence in [QUESTS.md](./QUESTS.md) for now; its pedagogical sequence is **not** advertised as the official unlock order. Before adding or moving a subject, require a verifiable authoritative named node list or an official Galaxy export (including project identifier and path) and record its provenance. If the canonical mapping contains edges, distinguish prerequisite/unlock edges from visual proximity.

### Next authoritative-evidence gate

Find an official 01edu campus Galaxy export, curriculum node configuration or authenticated API source that contains subject identifiers and placement. Cross-check every candidate name against the official `01-edu/public/subjects` tree and preserve original README/audit bytes. Until then, the track's **source-integrity and external-resource checks may pass** while its **Galaxy placement remains provisional**.
