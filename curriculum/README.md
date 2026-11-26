# Curriculum map

The learner-facing entry point. **New here? Start at step 1 below.**

Everything in this repository is either an **original 01edu statement/audit, preserved byte-for-byte**, or a
clearly-marked **editorial learning guide** added by this reconstruction. The two are always separated by a
`---` divider and a *Reconstruction learning guide* heading.

## How to study a path

1. **Pick a Piscine** and work its quests in the numbered order. If you are new to programming, start with
   **AI.GO** or **Legacy Beginner**; for the main engineering path start with **Go**.
2. For each exercise: read the original statement, implement it, then check yourself against the original
   **audit** where one exists. The editorial guide below the divider gives prerequisites, concepts, milestones
   and resources — it is study support, not grading criteria.
3. **Exam-bank exercises carry no guide on purpose**, so you can practise under exam-like conditions.
   **Raids** are group projects.
4. **Then move to the tracks** — the project work that follows a Piscine. The full recommended
   order is below; in short, the main line is Go → Imperative → JS → Full-Stack → Rust → Architecture,
   and specialisations come after it.

> **Ordering is editorial.** Quest grouping and project order are a reconstruction, not official 01edu
> Galaxy unlock metadata. See the [Galaxy placement register](./GALAXY-PLACEMENT-REGISTER.md): no unit
> claims verified placement.

## Recommended progression

The order the repository owner recommends. Steps marked optional can be skipped; the rest are the main line.

1. [AI.GO](./00-Piscines/piscine-ai-go/QUESTS.md)
2. [Legacy Beginner Piscine](./00-Piscines/piscine-legacy-beginner/QUESTS.md) _(optional)_
3. [Piscine Go](./00-Piscines/piscine-go/QUESTS.md)
4. [Algorithm](./04-Algorithm/INDEX.md) _(optional)_
5. [Imperative](./01-Imperative-Go/INDEX.md)
6. [Inner Ring](./06-Inner-Ring-Imperative-Algorithm/INDEX.md) _(optional)_
7. **Graphics** _(optional — no track in this repository)_
8. [Piscine JS](./00-Piscines/piscine-js/QUESTS.md)
9. [Full-Stack](./03-Full-Stack-JS/INDEX.md)
10. [Piscine UX](./00-Piscines/piscine-ux/QUESTS.md) _(optional)_ / [Piscine UI](./00-Piscines/piscine-ui/QUESTS.md) _(optional)_
11. [Full-Stack side branch](./08-Full-Stack-Side-Branch/INDEX.md) _(optional)_
12. [AdminSys](./05-AdminSys/INDEX.md) _(optional)_
13. [Piscine Rust](./00-Piscines/piscine-rust/QUESTS.md)
14. [Architecture](./02-Architecture-Rust/INDEX.md)
15. [Architecture outer branch](./07-Architecture-Outer-Branch/INDEX.md) _(optional)_

### Then any specialisation

After the core sequence, the learner may take any specialisation: where that specialisation has a Piscine, work the Piscine first, then its track.

- **Artificial Intelligence** — [Piscine](./00-Piscines/piscine-ai/QUESTS.md) then [track](./09-Artificial-Intelligence/INDEX.md)
- **Mobile & Applications** — [Piscine](./00-Piscines/piscine-flutter/QUESTS.md) then [track](./11-Mobile-and-Applications/INDEX.md)
- **Blockchain & Crypto** — [Piscine](./00-Piscines/piscine-blockchain/QUESTS.md) then [track](./13-Blockchain-and-Crypto/INDEX.md)
- **Cloud DevOps** — [Piscine](./00-Piscines/piscine-devops/QUESTS.md) then [track](./14-Cloud-DevOps/INDEX.md)
- **Java** — [Piscine](./00-Piscines/piscine-java/QUESTS.md) then [track](./15-Java/INDEX.md)
- **Video Games** — [track](./10-Video-Games/INDEX.md) _(no Piscine in this repository)_
- **Cybersecurity** — [track](./12-Cybersecurity/INDEX.md) _(no Piscine in this repository)_

> This progression is a **curatorial recommendation**, recorded in
> [`platform/data/learning-path.json`](../platform/data/learning-path.json) and checked in CI. It is **not**
> official 01edu Galaxy unlock metadata — see the
> [Galaxy placement register](./GALAXY-PLACEMENT-REGISTER.md), where no unit claims verified placement.

## Piscines (exercise practice)

| Piscine | Roadmap | Quest exercises | Also has |
| --- | --- | ---: | --- |
| **Go** | [roadmap](./00-Piscines/piscine-go/QUESTS.md) | 134 | [exam bank](./00-Piscines/piscine-go/exams/README.md), [raids](./00-Piscines/piscine-go/raids/README.md) |
| **JavaScript** | [roadmap](./00-Piscines/piscine-js/QUESTS.md) | 115 | [exam bank](./00-Piscines/piscine-js/exams/README.md), [raids](./00-Piscines/piscine-js/raids/README.md) |
| **Rust** | [roadmap](./00-Piscines/piscine-rust/QUESTS.md) | 102 | [exam bank](./00-Piscines/piscine-rust/exams/README.md), [raids](./00-Piscines/piscine-rust/raids/README.md) |
| **Java** | [roadmap](./00-Piscines/piscine-java/QUESTS.md) | 64 | [exam bank](./00-Piscines/piscine-java/exams/README.md), [raids](./00-Piscines/piscine-java/raids/README.md) |
| **DevOps (shell + Python)** | [roadmap](./00-Piscines/piscine-devops/QUESTS.md) | 65 | [exam bank](./00-Piscines/piscine-devops/exams/README.md), [raids](./00-Piscines/piscine-devops/raids/README.md) |
| **AI** | [roadmap](./00-Piscines/piscine-ai/QUESTS.md) | 21 | — |
| **Flutter** | [roadmap](./00-Piscines/piscine-flutter/QUESTS.md) | 22 | — |
| **Blockchain** | [roadmap](./00-Piscines/piscine-blockchain/QUESTS.md) | 44 | — |
| **UI** | [roadmap](./00-Piscines/piscine-ui/QUESTS.md) | 5 | — |
| **UX** | [roadmap](./00-Piscines/piscine-ux/QUESTS.md) | 7 | — |
| **AI.GO (beginner web)** | [roadmap](./00-Piscines/piscine-ai-go/QUESTS.md) | 22 | [exam bank](./00-Piscines/piscine-ai-go/exams/README.md), [raids](./00-Piscines/piscine-ai-go/raids/README.md) |
| **Legacy Beginner (earlier beginner JS + web)** | [roadmap](./00-Piscines/piscine-legacy-beginner/QUESTS.md) | 98 | [exam bank](./00-Piscines/piscine-legacy-beginner/exams/README.md), [raids](./00-Piscines/piscine-legacy-beginner/raids/README.md) |

All twelve are listed with structure notes in [00-Piscines/README.md](./00-Piscines/README.md).

## Tracks (project work)

| Track | Projects | Roadmap | Count | Galaxy placement |
| --- | --- | --- | ---: | --- |
| **Imperative Go** | [projects](./01-Imperative-Go/INDEX.md) | [roadmap](./01-Imperative-Go/QUESTS.md) | 8 | `reconstructed` |
| **Architecture Rust** | [projects](./02-Architecture-Rust/INDEX.md) | [roadmap](./02-Architecture-Rust/QUESTS.md) | 6 | `reconstructed` |
| **Full Stack JS** | [projects](./03-Full-Stack-JS/INDEX.md) | [roadmap](./03-Full-Stack-JS/QUESTS.md) | 6 | `reconstructed` |
| **Algorithm** | [projects](./04-Algorithm/INDEX.md) | [roadmap](./04-Algorithm/QUESTS.md) | 4 | `reconstructed` |
| **AdminSys** | [projects](./05-AdminSys/INDEX.md) | [roadmap](./05-AdminSys/QUESTS.md) | 6 | `reconstructed` |
| **Inner Ring Imperative Algorithm** | [projects](./06-Inner-Ring-Imperative-Algorithm/INDEX.md) | [roadmap](./06-Inner-Ring-Imperative-Algorithm/QUESTS.md) | 5 | `reconstructed` |
| **Architecture Outer Branch** | [projects](./07-Architecture-Outer-Branch/INDEX.md) | [roadmap](./07-Architecture-Outer-Branch/QUESTS.md) | 4 | `reconstructed` |
| **Full Stack Side Branch** | [projects](./08-Full-Stack-Side-Branch/INDEX.md) | [roadmap](./08-Full-Stack-Side-Branch/QUESTS.md) | 4 | `reconstructed` |
| **Artificial Intelligence** | [projects](./09-Artificial-Intelligence/INDEX.md) | [roadmap](./09-Artificial-Intelligence/QUESTS.md) | 22 | `reconstructed` |
| **Video Games** | [projects](./10-Video-Games/INDEX.md) | [roadmap](./10-Video-Games/QUESTS.md) | 11 | `partially-evidenced` |
| **Mobile and Applications** | [projects](./11-Mobile-and-Applications/INDEX.md) | — | 10 | `reconstructed` |
| **Cybersecurity** | [projects](./12-Cybersecurity/INDEX.md) | — | 20 | `reconstructed` |
| **Blockchain and Crypto** | [projects](./13-Blockchain-and-Crypto/INDEX.md) | — | 4 | `reconstructed` |
| **Cloud DevOps** | [projects](./14-Cloud-DevOps/INDEX.md) | — | 15 | `partially-evidenced` |
| **Java** | [projects](./15-Java/INDEX.md) | — | 11 | `partially-evidenced` |

## Reconstruction records (not study material)

These document how the reconstruction was built and verified:

- [`AGENT.md`](./AGENT.md) — dated engineering log, newest entry last
- [`OFFICIAL-CATALOG-RECONCILIATION.md`](./OFFICIAL-CATALOG-RECONCILIATION.md) — what exists upstream vs here
- [`GALAXY-PLACEMENT-REGISTER.md`](./GALAXY-PLACEMENT-REGISTER.md) — placement: evidence vs inference
- [`EXTERNAL-LINK-REPORT-2026-11-25.md`](./EXTERNAL-LINK-REPORT-2026-11-25.md) — external link validation
- [`00-Piscines/ASSET-PROVENANCE.md`](./00-Piscines/ASSET-PROVENANCE.md) — where every restored asset came from
