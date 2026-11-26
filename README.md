# 01Edu Galaxy — reconstructed learning curriculum

A source-backed reconstruction of the 01Edu Galaxy into navigable, progressive learning paths. Original
subject statements and public peer audits are preserved **byte-for-byte**; editorial prerequisites, skills,
resources and quest sequencing are added alongside them and always clearly separated.

**Status (2026-11-26):** all reconstruction and validation milestones are met; **v1.0 is not yet tagged.**
Guide coverage is complete and every automated gate passes. Two acceptance items remain open by choice:
a licensing/attribution review, and tagging the release itself.

## Start learning

👉 **[Open the curriculum map](./curriculum/README.md)** — the learner-facing entry point.

1. **Pick a Piscine** and work its quests in the numbered order. New to programming? Start with **AI.GO** or
   **Legacy Beginner**. For the main engineering path, start with **Go**.
2. For each exercise: read the original statement, implement it, then check yourself against the original
   **audit** where one exists. The editorial guide below the `---` divider is study support, not grading criteria.
3. **Exam-bank exercises carry no guide on purpose** (exam-like conditions). **Raids** are group projects.
4. **Then move to the tracks** — the project work after a Piscine: Go → Imperative, Rust → Architecture,
   JavaScript → Full Stack.

> Quest grouping and project ordering are an **editorial reconstruction**, not official Galaxy unlock
> metadata. See the [Galaxy placement register](./curriculum/GALAXY-PLACEMENT-REGISTER.md): of 27 units,
> **none** claims verified placement.

## Reconstruction status — verified 2026-11-26

All figures below are produced by the validators in CI, not inherited from planning documents.

| Metric | Verified value |
|---|---:|
| Official subject roots upstream (pinned `cf255dd8`) | 1,233 |
| Present in this repository | **1,220** (1,214 byte-exact + 6 adapted) |
| Absent | 13 — recorded out-of-scope stubs/overviews |
| Official files verified present or recorded as exceptions | **1,968 / 1,968** (0 errors) |
| Piscines | 12 |
| Piscine quest exercises — all with learning guides | **699 / 699** |
| Tracks | 15 |
| Track projects — all with learning guides | **135 / 135** |
| Exam-bank exercises (Go / Rust / JS) | 185 (+ exam-rules note) / 44 / 28 |
| Raids (group projects) | 19 across 7 Piscines |
| Galaxy placement records (verified / partially-evidenced / reconstructed) | 0 / 3 / 24 |
| Automated CI checks | 53, all passing |

The upstream snapshot is [01-edu/public at cf255dd8](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects).
The 13 absent roots are classified stubs, **not** unrecovered exercises; see
[catalog reconciliation](./curriculum/OFFICIAL-CATALOG-RECONCILIATION.md).

## Maintainer workflow

- Read the [agent handoff](./curriculum/AGENT.md), [catalog reconciliation](./curriculum/OFFICIAL-CATALOG-RECONCILIATION.md) and [pinned diff](./curriculum/OFFICIAL-SUBJECT-DIFF-REFRESH-2026-11-06.json).
- Work on a fresh branch from master; preserve original README/audit/asset bytes and clearly separate editorial guidance.
- Update indexes, source manifests, validators and the agent handoff in each batch. Verify actual CI results before merging via pull request.
- Remaining acceptance items: licensing/attribution review, and tagging the v1.0 release. All validation gates (official-file completeness, relative links, external links, Galaxy placement register) are implemented and passing.

## Historical category inventory

The following table is retained for provenance only; **its counts are historical and superseded** by the verified table above. Several tracks have since grown (e.g. Cybersecurity 11 → 20, Cloud DevOps 7 → 15, Video Games 10 → 11).

| Category | Projects | Files |
|---|---|---|
| [Piscines](curriculum/00-Piscines/INDEX.md) | historical: 8 piscines, 400+ exercises (now **12** Piscines, 699 quest exercises) | |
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
- Labels read from a low-resolution image and matched by best guess: `aget`→`wget`, `netflix`→`netfix`, `get-a-zoom`→`get-a-room`, `kahoot`→`kaquiz`. All four folders exist and their statements were read during the guide pass. Note `kaquiz`'s own statement describes a friend-location tracker, not a quiz — the name is an upstream mismatch, left unchanged.
- `00-Piscines` originally held 8 Piscines (Go, JS and Rust from the supplied archive, the rest from the repo); it now holds **12** after Java, DevOps, AI.GO and Legacy Beginner were recovered. Their exercises are not repeated in the category folders.


## Progressive Piscine quests

[Explore the twelve Piscines and their numbered quest sequences](./curriculum/00-Piscines/README.md).

> **Not yet a tagged v1.0 release.** Every relative link and image reference in the curriculum is now checked in CI (38 unresolvable links inside preserved original text are individually recorded as upstream gaps). See [the handover](./curriculum/AGENT.md) for the remaining acceptance items.
