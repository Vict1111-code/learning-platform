# 01Edu Galaxy — reconstructed learning curriculum

A source-backed reconstruction of the 01Edu Galaxy into navigable, progressive learning paths. This independent learning repository preserves original subject contracts and public peer audits where available, while adding editorial prerequisites, skills, learning resources and quest sequencing.

**Status (2026-11-25): development baseline integrated into master via PR #1; not a completed curriculum release.**

## Start learning

1. Explore the [twelve Piscines](./curriculum/00-Piscines/README.md). Go, JavaScript, Rust, Java, DevOps, AI.GO and Legacy Beginner each have quests, an exam bank (checkpoints) and raids.
2. Follow Go → Imperative, Rust → Architecture, or JavaScript → Full Stack using the numbered quest guides and corresponding project indexes below.
3. Progress through supporting branches and specializations according to verified prerequisites; editorial sequencing is not official Galaxy unlock metadata.
4. Read the original subject requirements, implement the exercise, and use its original audit where one is available.

## Reconstruction status

| Metric | Last documented value |
|---|---:|
| Official upstream subject directories (pinned snapshot) | 801 |
| Indexed Piscine exercises | 435 |
| Recovered original exercises (Go / Rust / JS) | 13 / 13 / 5 |
| Optional JS DOM source variants | 4 |
| Recovered audited projects and Piscine raids (2026-11-25) | 25 |
| Official subject roots (content inventory, 2026-11-25) | 1,233 |
| Exam bank exercises Go / Rust / JS (2026-11-25) | 184 / 44 / 28 |
| New Piscines Java / DevOps / AI.GO quest exercises (2026-11-25) | 64 / 65 / 22 |
| Java track projects (`curriculum/15-Java`) | 11 |
| JS Piscine Quest 09 Node.js / Legacy Beginner Piscine quest exercises (2026-11-25) | 12 / 98 |
| Unmatched-name candidates (derived residual, not fresh diff) | 420 |

The upstream snapshot is [01-edu/public at cf255dd8](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects). The 420 candidates are not confirmed missing exercises. Historical variants, aliases, fixtures and non-Galaxy content require classification. Counts above are inherited from the documented November 6 recovery batches, not a fresh tree inventory.

## Maintainer workflow

- Read the [agent handoff](./curriculum/AGENT.md), [catalog reconciliation](./curriculum/OFFICIAL-CATALOG-RECONCILIATION.md) and [pinned diff](./curriculum/OFFICIAL-SUBJECT-DIFF-REFRESH-2026-11-06.json).
- Work on a fresh branch from master; preserve original README/audit/asset bytes and clearly separate editorial guidance.
- Update indexes, source manifests, validators and the agent handoff in each batch. Verify actual CI results before merging via pull request.
- Remaining gates: fresh tree reconciliation, source/audit semantic review, original assets and external links, authoritative Galaxy placement, and current CI.

## Historical category inventory

The following table is retained for provenance; project and file counts are not current independent exercise totals.

| Category | Projects | Files |
|---|---|---|
| [Piscines (all 8 hub nodes)](curriculum/00-Piscines/INDEX.md) | 8 piscines, 400+ exercises | |
| [Imperative (Piscine Go)](curriculum/01-Imperative-Go/INDEX.md) | 6 | 61 |
| [Architecture (Piscine Rust)](curriculum/02-Architecture-Rust/INDEX.md) | 6 | 19 |
| [Full-Stack (Piscine JS)](curriculum/03-Full-Stack-JS/INDEX.md) | 6 | 28 |
| [Algorithm](curriculum/04-Algorithm/INDEX.md) | 4 | 8 |
| [AdminSys](curriculum/05-AdminSys/INDEX.md) | 6 | 16 |
| [Inner ring (between Imperative and Algorithm)](curriculum/06-Inner-Ring-Imperative-Algorithm/INDEX.md) | 5 | 21 |
| [Architecture outer branch](curriculum/07-Architecture-Outer-Branch/INDEX.md) | 5 | 13 |
| [Full-Stack side branch](curriculum/08-Full-Stack-Side-Branch/INDEX.md) | 4 | 8 |
| [Artificial Intelligence](curriculum/09-Artificial-Intelligence/INDEX.md) | 5 | 16 |
| [Video Games](curriculum/10-Video-Games/INDEX.md) | 10 | 24 |
| [Mobile & Applications](curriculum/11-Mobile-and-Applications/INDEX.md) | 10 | 27 |
| [Cybersecurity](curriculum/12-Cybersecurity/INDEX.md) | 11 | 24 |
| [Blockchain & Crypto](curriculum/13-Blockchain-and-Crypto/INDEX.md) | 4 | 9 |
| [Cloud DevOps](curriculum/14-Cloud-DevOps/INDEX.md) | 7 | 46 |
| [Java projects](curriculum/15-Java/INDEX.md) (added 2026-11-25) | 11 | |

## Count clarification — 2026-11-05

The `Projects` and `Files` columns in the historical table above use **different units**. For Imperative Go, `6 Projects` refers to six parent projects and `61 Files` is a historical file tally; it does **not** establish 61, 62, or any other number of independent exercises. The reconstructed path currently contains **23 verified subject READMEs** (6 parents and 17 extensions). See [Imperative Go catalog reconciliation](./curriculum/01-Imperative-Go/CATALOG-RECONCILIATION.md). The historical table is retained unchanged for audit provenance.

## Notes
- `make-your-own` (Architecture outer branch) was not found in the public repo, so it is not included.
- Labels read from a low-resolution image and matched by best guess: `aget`→`wget`, `netflix`→`netfix`, `get-a-zoom`→`get-a-room`, `kahoot`→`kaquiz`. Check these four.
- `00-Piscines` holds the 8 piscines: Go, JS and Rust from your zip, the others from the repo. Their exercises are not repeated in the category folders.


## Progressive Piscine quests

[Explore the eight Piscines and their numbered quest sequences](./curriculum/00-Piscines/README.md).

> **Development baseline:** Relative paths in historical source material may still need updating following quest-folder moves. This curriculum is not a completed v1.0 release; see [the handover](./curriculum/AGENT.md) for outstanding quality gates.
