# Architecture Outer Branch — Official Galaxy placement review

**Evidence review:** 2026-11-06  
**Finding:** Four verified original parent subjects, **no authenticated 01edu Galaxy node-and-edge export** for this branch. This document prevents editorial grouping or OCR/map labels being mistaken for official unlock prerequisites.

## Evidence hierarchy

1. **Canonical subject identity — verified.** The official `01-edu/public@master/subjects/` directory contains `corewar`, `system-monitor`, `wget` and `zappy`, each with a statement and audit matching this reconstructed track by Git blob SHA. They are real independent 01edu subjects.
2. **Original project placement in the historical screenshot — provisional.** The [existing local INDEX](./INDEX.md) notes `corewar`, `zappy`, `system-monitor` and a hard-to-read `aget` label interpreted as wget. This is a cataloging interpretation based on a visual reference, **not** a machine-readable assignment of node ID, edges or unlock conditions.
3. **Other possible screenshot label — not verified.** The same old INDEX records `make-your-own` but could not map it to a source-backed independent subject. A current official `01-edu/public/subjects/` directory listing has **no `make-your-own` directory**. There is an entirely different [`subjects/your-own`](https://github.com/01-edu/public/tree/master/subjects/your-own) whose official README is a short JavaScript reduce/filter/map exercise; it is **not evidence of an Architecture Outer Branch project**.
4. **Published 01edu graph code — not unlock metadata.** [`01-edu/graph`](https://github.com/01-edu/graph) contains `graph.js`, `lib.js` and an `index.html` displaying an SVG/graph user interface. Its checked directory does **not** supply a named Architecture Outer Branch Galaxy node list or prerequisite-edge export. A graph drawing library is not the curriculum graph.
5. **Historical planning estimate — unresolved.** The user-supplied track planning count **14** has not been linked to fourteen official independent names, paths and unlock edges. Four verified sources do not prove that exactly ten others exist or which branch they belong to.

## Source identity evidence

| Candidate label | Official source directory | Original statement/audit | Galaxy node identity | Unlock/predecessor edges |
| --- | --- | --- | --- | --- |
| corewar | [`subjects/corewar`](https://github.com/01-edu/public/tree/master/subjects/corewar) | Verified | Not authenticated | Unknown |
| zappy | [`subjects/zappy`](https://github.com/01-edu/public/tree/master/subjects/zappy) | Verified | Not authenticated | Unknown |
| system-monitor | [`subjects/system-monitor`](https://github.com/01-edu/public/tree/master/subjects/system-monitor) | Verified | Not authenticated | Unknown |
| `aget` (possible `wget`) | [`subjects/wget`](https://github.com/01-edu/public/tree/master/subjects/wget) | Verified for **wget**, not for OCR label `aget` | Tentative map reading | Unknown |
| `make-your-own` | **No exact official directory found** in inspected `subjects/` listing | Not verified | Unknown | Unknown |

The official public repository currently holds **hundreds of independent source subjects across many tracks**; neither its whole flat listing nor the historical curriculum screenshot provides verified edges or course milestones for this subset.

## What evidence would close this gate

Obtain a first-party, versioned 01edu Galaxy path/graph export (ideally JSON/CSV) containing **node ID, official title, source subject slug/path, branch/path identifier, predecessor IDs and unlock conditions**. Record the export's upstream URL, revision/time and cryptographic fingerprint. Then compare exact node slugs with the verified source directories, and explicitly classify collisions, renamed nodes, nested optional extensions and OCR-only labels. Only after that can the branch project count and order be described as **official**.

Until such evidence is available, [QUESTS.md](./QUESTS.md) is an **editorial learning order**: wget → System Monitor → Core War → Zappy. It is useful pedagogically but does not claim official course placement. Avoid creating placeholders solely to reach the planning total 14.

## Additional official-source and history check — 2026-11-06

Follow-up discovery searched first-party `01-edu/public` source folders, the official project's public GitHub history and issue/commit search, and the `01-edu/graph` source-renderer repository. No **versioned Galaxy curriculum-specific node/edge dataset** was authenticated. A renderer/demo is not the unlock graph, and a full `subjects/` directory listing does not specify branch membership. The historical branch count **14** therefore remains a planning estimate, not an independently certified count. The exact export fields needed for closure and a ready-to-send request are specified in [ASSESSOR-CLARIFICATIONS.md](./ASSESSOR-CLARIFICATIONS.md). The metadata's `official_unlock_edges` and `actual_official_branch_node_count` remain explicitly null in [OPEN-QUESTIONS-EVIDENCE.json](./OPEN-QUESTIONS-EVIDENCE.json); do not fill them with editorial guesses.
