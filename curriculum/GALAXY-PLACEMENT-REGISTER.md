# Galaxy placement register — 2026-11-26

Release-checklist item: *"Galaxy placement is verified or explicitly marked as reconstructed."*
This register answers that for **every** curriculum unit and keeps **evidence separate from inference**.

Machine-readable source: [`GALAXY-PLACEMENT-REGISTER.json`](./GALAXY-PLACEMENT-REGISTER.json),
enforced in CI by [`scripts/validate_galaxy_placement.py`](../scripts/validate_galaxy_placement.py).

## Headline

**No authoritative Galaxy export has been obtained**, so **no unit claims `verified`** — by design, and the
CI gate rejects any record that claims it while no export is recorded. Current state:
**24 reconstructed**,
**3 partially-evidenced**,
**0 verified** across 27 units (15 tracks + 12 Piscines).

What would change this: An official 01edu Galaxy export, campus curriculum node configuration or authenticated API response containing subject identifiers AND placement/edges. None has been obtained, so NO unit may claim placement_status 'verified'.

## Status values

| Status | Meaning |
| --- | --- |
| `verified` | Confirmed against an authoritative machine-readable Galaxy source. **Currently unused.** |
| `partially-evidenced` | Some ordering/prerequisite relationships are evidence-backed, but official node placement is still not established. |
| `reconstructed` | Placement and ordering are editorial reconstruction. **Explicitly not official.** |

## Evidence classes — and what each does *not* prove

| Class | Scope |
| --- | --- |
| `official-source-tree` | The pinned 01-edu/public@cf255dd8 subjects/ tree. Proves a subject exists, its authentic bytes, and its upstream folder grouping (e.g. java/projects/*, devops/*). **Does NOT** encode Galaxy node positions, unlock edges or difficulty. |
| `source-internal-cross-reference` | One official statement naming another subject as input or predecessor. Proves a real prerequisite relationship between those two subjects. **Does NOT** prove Galaxy adjacency or unlock conditions. |
| `user-supplied-galaxy-screenshot` | A Galaxy screenshot supplied by the repository owner. Yields ordering hypotheses and visible grouping. **NOT** a machine-readable export: no named nodes, edges, conditions or counts. |
| `community-catalog` | A third-party 01edu-related project list. Weak secondary corroboration that a name exists in an 01edu context. Proves nothing about this curriculum's topology. |
| `editorial-inference` | A reconstruction decision based on statement content and teaching order. Explicitly NOT evidence of official placement. |

## Tracks

| Track | Placement | Evidence classes | Notes |
| --- | --- | --- | --- |
| [`01-Imperative-Go`](./01-Imperative-Go/INDEX.md) | reconstructed | official-source-tree, source-internal-cross-reference | Quest order is editorial; QUESTS.md already disclaims official Galaxy unlock order. |
| [`02-Architecture-Rust`](./02-Architecture-Rust/INDEX.md) | reconstructed | official-source-tree | QUESTS.md disclaims official unlock sequence. |
| [`03-Full-Stack-JS`](./03-Full-Stack-JS/INDEX.md) | reconstructed | official-source-tree | QUESTS.md disclaims official unlock order and placements. |
| [`04-Algorithm`](./04-Algorithm/INDEX.md) | reconstructed | official-source-tree | No verified Galaxy unlock list. |
| [`05-AdminSys`](./05-AdminSys/INDEX.md) | reconstructed | official-source-tree | Six source-confirmed projects; the historical count of 17 is unverified and absent subjects must not be invented. |
| [`06-Inner-Ring-Imperative-Algorithm`](./06-Inner-Ring-Imperative-Algorithm/INDEX.md) | reconstructed | official-source-tree, community-catalog, user-supplied-galaxy-screenshot | Has a full evidence review: GALAXY-PLACEMENT-REVIEW.md. Five parents verified; the historical count of 22 is unverified. |
| [`07-Architecture-Outer-Branch`](./07-Architecture-Outer-Branch/INDEX.md) | reconstructed | official-source-tree | Has GALAXY-EVIDENCE.md; no node identifiers or prerequisite edges verified. |
| [`08-Full-Stack-Side-Branch`](./08-Full-Stack-Side-Branch/INDEX.md) | reconstructed | official-source-tree | No verified Galaxy node list; absent subjects must not be invented. |
| [`09-Artificial-Intelligence`](./09-Artificial-Intelligence/INDEX.md) | reconstructed | official-source-tree | Editorial sequence; requires a node/prerequisite-edge export before being called official. Statements come from the Branch-AI repo, pinned separately in SOURCE-MANIFEST.json. |
| [`10-Video-Games`](./10-Video-Games/INDEX.md) | partially-evidenced | user-supplied-galaxy-screenshot, source-internal-cross-reference | QUESTS.md order follows the visible Video Games branch nodes of the user-supplied screenshot (top to bottom) and is enforced by validate_video_games.py; this is a visual hypothesis, not verified unlock order. Ten local snapshots are upstream-unverified; 2-5-d-adventure is official. |
| [`11-Mobile-and-Applications`](./11-Mobile-and-Applications/INDEX.md) | reconstructed | official-source-tree | Placement record added 2026-11-26 (previously none). Official subjects/mobile-dev/*. Track mixes Flutter builds with UX/UI design projects, which suggests the upstream grouping is thematic rather than a single skill ladder. |
| [`12-Cybersecurity`](./12-Cybersecurity/INDEX.md) | reconstructed | official-source-tree | Placement record added 2026-11-26 (previously none). Official subjects/cybersecurity/*. INDEX order is editorial; image-inspector and inspector-image are two distinct subjects, not a sequence. |
| [`13-Blockchain-and-Crypto`](./13-Blockchain-and-Crypto/INDEX.md) | reconstructed | official-source-tree, source-internal-cross-reference | Placement record added 2026-11-26 (previously none). node-dashboard's private network is reused by later projects, which is a content dependency, not verified unlock order. |
| [`14-Cloud-DevOps`](./14-Cloud-DevOps/INDEX.md) | partially-evidenced | official-source-tree, source-internal-cross-reference | Placement record added 2026-11-26 (previously none). A four-project chain is evidence-backed from the statements themselves (see dependency_edges); the rest of the ordering is editorial. |
| [`15-Java`](./15-Java/INDEX.md) | partially-evidenced | official-source-tree, source-internal-cross-reference | INDEX.md already states placement is unverified. Two edges are evidence-backed (see dependency_edges); otherwise editorial. |

## Piscines

All 12 Piscines (`Piscines/piscine-go`, `Piscines/piscine-js`, `Piscines/piscine-rust`, `Piscines/piscine-ai`, `Piscines/piscine-flutter`, `Piscines/piscine-blockchain`, `Piscines/piscine-ui`, `Piscines/piscine-ux`, `Piscines/piscine-java`, `Piscines/piscine-devops`, `Piscines/piscine-ai-go`, `Piscines/piscine-legacy-beginner`) are recorded as
**reconstructed**: quest grouping and order are editorial, derived from statement content and
prerequisites. No official Piscine-internal Galaxy ordering has been verified.

## Evidence-backed dependency edges

Each edge is quoted verbatim from an official statement and proves a content prerequisite between those two subjects only. It does NOT imply a Galaxy unlock edge.
Each quote below is verified to occur in one of the two statements, and CI re-checks that on every run —
a fabricated edge fails the build.

| Edge | Kind | Quote from the official statement |
| --- | --- | --- |
| `widget-factory` → `zombie-ai` | reuses-artifact | "Migrate your WidgetFactory project to integrate it to this one" |
| `crud-master` → `play-with-containers` | reuses-artifact | "services described in the `crud-master` project" |
| `play-with-containers` → `orchestrator` | reuses-artifact | "You can use the Dockerfiles provided" |
| `orchestrator` → `cloud-design` | reuses-artifact | "By using your solutions in your previous projects `crud-master`," |
| `buy-01` → `buy-02` | continues | "components you've developed in previous projects" |
| `buy-02` → `nexus` | reuses-artifact | "Clone buy-02 project repository" |
| `travel-plan` → `lets-travel` | continues | "enhance the Travel Management System" |

## Prior per-track reviews (retained)

- [`06-Inner-Ring-Imperative-Algorithm/GALAXY-PLACEMENT-REVIEW.md`](./06-Inner-Ring-Imperative-Algorithm/GALAXY-PLACEMENT-REVIEW.md) — full evidence hierarchy, and why the historical count of 22 cannot be treated as project truth.
- [`07-Architecture-Outer-Branch/GALAXY-EVIDENCE.md`](./07-Architecture-Outer-Branch/GALAXY-EVIDENCE.md)
- `10-Video-Games/QUESTS.md` — records that the user-supplied screenshot gives visual order only.

## Rules for changing this register

1. Never upgrade a unit to `verified` without an authoritative export recorded in the JSON; CI blocks it.
2. Never add a dependency edge unless the quote appears verbatim in one of the two statements; CI blocks it.
3. Visual proximity in a screenshot is an ordering *hypothesis*, never an unlock edge.
4. Do not infer missing subjects from historical planning counts (see the Inner Ring review).
