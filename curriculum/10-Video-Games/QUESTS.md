# Video Games — Progressive Learning Quests

> **Provisional editorial order (2026-11-06).** The user supplied a Galaxy screenshot as a visual reference for curriculum topology. Visible grouping is a useful source of ordering hypotheses, but not a machine-readable export of named unlock nodes, prerequisites or conditions. Do not present the ordering below as official Galaxy unlock order.
>
> The existing [INDEX.md](./INDEX.md) identifies **10 named project directories**, not an independently certified list of the historical planning estimate of **25**. Preserve all official statements, peer audits, assets and existing directories.

## Quest 01 — Core gameplay and interface (Galaxy visual order)

1. [Firing Range](./firing-range/README.md) — [audit](./firing-range/audit/README.md): weapons, projectile physics, moving targets and HUD feedback.
2. [Widget Factory](./widget-factory/README.md) — [audit](./widget-factory/audit/README.md): inputs, pause screen, menu widgets and graphics settings.
3. [Army of One](./army-of-one/README.md) — [audit](./army-of-one/audit/README.md): third-person input, animation blueprints, aiming and upper/lower-body animation.

## Quest 02 — Physics and enemy behavior

4. [Vehicle Physics](./vehicle-physics/README.md) — [audit](./vehicle-physics/audit/README.md): car blueprint inheritance, possession, entering and exiting vehicles.
5. [Zombie AI](./zombie-ai/README.md) — [audit](./zombie-ai/audit/README.md): wave spawning and combat. **Confirmed statement dependency:** migrate the Widget Factory settings.

## Quest 03 — Network sessions and immersive navigation

6. [Nascar Online Alpha](./nascar-online-alpha/README.md) — [audit](./nascar-online-alpha/audit/README.md): extend the Epic Vehicle Game starter with online racing; Vehicle Physics is conceptual preparation, not a verified required input project.
7. [Mouse VR](./mouse-vr/README.md) — [audit](./mouse-vr/audit/README.md): scene capture, panoramic materials and mouse-only interaction.

## Quest 04 — Complete games and platforms

8. [The Pages](./the-pages/README.md) — [audit](./the-pages/audit/README.md): environmental navigation, pursuing enemy and collectibles.
9. [Stealth Boom](./stealth-boom/README.md) — [audit](./stealth-boom/audit/README.md): stealth AI, animations and playable mission loop.
10. [Jumpo](./jumpo/README.md) — [audit](./jumpo/audit/README.md): Paper2D side-scrolling, touch input and Android SDK packaging.

**Visual sequencing:** The project order above follows the visible Video Games branch nodes from the user-supplied Galaxy screenshot (top to bottom). It does **not** prove sequential unlock requirements or official hidden dependency rules.

## Evidence and quality gates

- [x] Verified the existence of all **10 local project statement READMEs** and **10 local audit READMEs** on `feat/piscine-progressive-quests`.
- [x] Inspected statement introductions individually for the core learning themes; identified the Widget Factory reuse requirement from Zombie AI.
- [x] Recorded that the user-supplied Galaxy screenshot is a visual reference for the curriculum; its exact unlock edges and node count are not represented as verified machine-readable metadata.
- [ ] Compare original project statement and audit bytes to authoritative upstream source. A direct lookup of `01-edu/public@master/subjects/firing-range/README.md` returned 404; first-party provenance must be located rather than assumed.
- [ ] Inventory nested directories, archives and external assets; verify project-specific Unreal Engine version compatibility and copyright/license constraints.
- [ ] Audit every acceptance condition against each statement and original peer audit.
- [ ] Reconcile the historical planning figure **25** with an authoritative **named** Galaxy subject roster, not arithmetic guesses.
- [ ] Add automated integrity/link/asset validation and review placements against the supplied Galaxy at readable node-level resolution.

**No learner project was built, compiled or peer-audited in this batch.** This document is navigation guidance, not a completion certificate.

## Source integrity and audit provenance

Read [PROVENANCE-AND-AUDIT.md](./PROVENANCE-AND-AUDIT.md) and [LOCAL-SNAPSHOT-MANIFEST.json](./LOCAL-SNAPSHOT-MANIFEST.json) before claiming equivalence to an upstream original. Ten original-looking local READMEs and ten peer audits are now **pinned local snapshots**, not authenticated first-party originals. A new offline validator checks these local hashes and four example images; it does **not** download starter ZIPs or test gameplay. The only confirmed cross-project import requirement remains Widget Factory → Zombie AI. Source and Galaxy placement verification are still open.
