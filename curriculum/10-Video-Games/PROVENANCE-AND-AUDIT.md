# Video Games — Source, Asset and Prerequisite Evidence

**Recorded:** 2026-11-06 | **Branch:** `feat/piscine-progressive-quests`

## Source-of-truth levels

1. **Verified local repository:** 10/10 READMEs and 10/10 `audit/README.md` files were directly fetched from the working branch. Their Git blob SHA-1 identities are pinned in [LOCAL-SNAPSHOT-MANIFEST.json](./LOCAL-SNAPSHOT-MANIFEST.json). This proves the bytes in this repository, **not** their original author or upstream identity.
2. **Unresolved first-party origin:** Direct attempts to locate `subjects/firing-range/README.md` in `01-edu/public@master` returned 404. Code searches of the public 01edu repo for several Unreal project names also returned no results. The corresponding `subjects/<project>/README.md` paths in the user's `01edu_public` copy did not resolve. No official source/audit byte-equivalence certification is made for any of these ten.
3. **External instructional assets:** README references below have been inventoried; URLs are **not** authenticated by successful download/CRC or version/size checks. Treat these as pending external-resource gates.
4. **Official Galaxy:** user-provided image shows the Video Games branch and named nodes. The **ten named Video Games nodes are visible** in this screenshot, top to bottom: `firing-range`, `widget-factory`, `army-of-one`, `vehicle-physics`, `zombie-ai`, `nascar-online-alpha`, `mouse-vr`, `the-pages`, `stealth-boom`, `jumpo`. Their visual order is reflected in QUESTS.md and enforced by the offline validator. The image does **not** establish machine-readable unlock conditions, precise branch IDs or a certified historical count of 25.

## Source and assessment ledger

| Project | Statement and audit in working branch | Starter / images / dependencies in statement | Assessment emphasis (from audit) |
| --- | --- | --- | --- |
| [firing-range](./firing-range/README.md) | Both verified local | Four local image references in statement; three existing pinned JPGs | menu, sensitivity, crosshair, ammunition, score and hit accuracy |
| [widget-factory](./widget-factory/README.md) | Both verified local | Tutorial video and Blueprints; no original ZIP established | movement, dynamic coordinate display, Escape/pause, settings widgets |
| [army-of-one](./army-of-one/README.md) | Both verified local | `https://assets.01-edu.org/Unreal-Engine-Piscine/ArmyOfOne.zip` | input, animation blueprint, Blend Space, aim/control rig and attack transitions |
| [vehicle-physics](./vehicle-physics/README.md) | Both verified local | `https://assets.01-edu.org/Unreal-Engine-Piscine/VehiclePhysics.zip` | three vehicles, `BaseCar` inheritance, doors, possession and drive physics |
| [zombie-ai](./zombie-ai/README.md) | Both verified local | `https://assets.01-edu.org/Unreal-Engine-Piscine/ZombieAI.zip`; explicitly reuses Widget Factory settings | menu, muzzle-based bullets, enemy health/death, wave gameplay |
| [nascar-online-alpha](./nascar-online-alpha/README.md) | Both verified local | Epic Marketplace **Vehicle Game** starter link | host/join, server settings, LAN/online sessions, gameplay sync |
| [mouse-vr](./mouse-vr/README.md) | Both verified local | `https://assets.01-edu.org/Unreal-Engine-Piscine/MouseVR.zip` | mouse-only controls, directed interaction points and 360-degree worlds |
| [the-pages](./the-pages/README.md) | Both verified local | `ThePages.zip`, optional `Creeps.zip` at `assets.01-edu.org/Unreal-Engine-Projects/ThePages/` | menu and nocturnal terrain, map design, pursuit and collectibles |
| [stealth-boom](./stealth-boom/README.md) | Both verified local | `https://assets.01-edu.org/gamedev/stealth-boom-assets.zip` plus pinned `resources/mgsmeme.png` | settings confirmation/revert, stealth mission logic and AI |
| [jumpo](./jumpo/README.md) | Both verified local | `Jumpo.zip`, optional `TappyChicken.zip` at `assets.01-edu.org/Unreal-Engine-Projects/Jumpo/` | five menu categories, leaderboard, stats, Android game loop |

The rows describe **selected** statement/audit requirements, not a complete clause-by-clause acceptance matrix. No downloaded external ZIP contents have been verified, and no audit was executed.

## Pinned local visual assets (actual repository blob SHAs)

| Local relative path | Git SHA-1 |
| --- | --- |
| `firing-range/resources/fgm.jpg` | `c6604989ebf0f3ed3a1b2785fc63ff17985eca5f` |
| `firing-range/resources/example1.jpg` | `3f99487ca5155b4793ff93f422887c7bc6041f32` |
| `firing-range/resources/example2.jpg` | `2285b16661750b2b3b2741f6f82bc5d5e07fe95f` |
| `stealth-boom/resources/mgsmeme.png` | `e4576997496f2226d366638400e304c976a9fb08` |

These four files were probed using binary-safe GitHub reads and pinned. An independent repository-wide binary asset and archive enumeration remains to be done. No third-party asset license is presumed.

## Dependency matrix

| Relationship | Evidence | Treatment |
| --- | --- | --- |
| Widget Factory → Zombie AI | Zombie AI text specifically instructs importing/migrating the WidgetFactory Settings functionality | **Confirmed source requirement** |
| Vehicle Physics → Nascar Online Alpha | Similar subject matter, but Nascar explicitly instructs using Epic Marketplace Vehicle Game | **Recommended conceptual preparation only** |
| Firing Range → Zombie AI | Both have weapon/projectile tasks; Zombie AI points to a provided assets package rather than explicitly requiring a Firing Range submission | **Recommended conceptual preparation only** |
| Widget Factory → Stealth Boom | Both involve settings menus, but no specific required source-project import established | **Recommended conceptual preparation only** |
| Other ordered quests | General teaching progression | **Editorial, not official Galaxy edges** |

## CI implementation and limits

`scripts/validate_video_games.py` checks local project source/audit Git blob hashes, known local images, navigation, and the confirmed dependency edge. It reports unresolved source-relative links as warnings without rewriting original statements. It deliberately **does not fetch URLs, run binaries, check licenses or assert first-party origin**.

### Still required

- Find a dated authoritative first-party repository/archive containing each exact game statement and peer audit. Compare bytes, and record immutable upstream blobs and revisions **separately** from local manifest.
- Inspect entire tree, downloadable starter ZIPs, expected engine/plugin version and file safety, and asset licenses.
- Produce full requirement-level statement-to-audit traceability per game (including whether an audit tests every requirement).
- Obtain a first-party Galaxy roster and unlock edges rather than assuming 25 projects.
- Run Unreal Engine builds, gameplay checks and peer audits in an appropriate GUI/SDK environment.
