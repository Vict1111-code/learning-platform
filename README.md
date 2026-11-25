# 01 Edu galaxy: project instructions and audits

Source: `01edu_public` repo (subjects folder), organised by Galaxy categories. All curriculum categories reside under [`curriculum/`](./curriculum/); the Piscines have separate [ordered quest learning paths](./curriculum/00-Piscines/README.md). AI projects also carry the older copy from the `Branch-AI` repo where its text differs.

Each project folder holds `README.md` (instructions/requirements) and `audit/README.md` (audit questions). Sub-projects sit inside their parent folder.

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

## Count clarification — 2026-11-05

The `Projects` and `Files` columns in the historical table above use **different units**. For Imperative Go, `6 Projects` refers to six parent projects and `61 Files` is a historical file tally; it does **not** establish 61, 62, or any other number of independent exercises. The reconstructed path currently contains **23 verified subject READMEs** (6 parents and 17 extensions). See [Imperative Go catalog reconciliation](./curriculum/01-Imperative-Go/CATALOG-RECONCILIATION.md). The historical table is retained unchanged for audit provenance.

## Notes
- `make-your-own` (Architecture outer branch) was not found in the public repo, so it is not included.
- Labels read from a low-resolution image and matched by best guess: `aget`→`wget`, `netflix`→`netfix`, `get-a-zoom`→`get-a-room`, `kahoot`→`kaquiz`. Check these four.
- `00-Piscines` holds the 8 piscines: Go, JS and Rust from your zip, the others from the repo. Their exercises are not repeated in the category folders.


## Progressive Piscine quests

[Explore the eight Piscines and their numbered quest sequences](./curriculum/00-Piscines/README.md).

> **Development baseline:** Relative paths in historical source material may still need updating following quest-folder moves. This curriculum is not a completed v1.0 release; see [the handover](./curriculum/AGENT.md) for outstanding quality gates.
