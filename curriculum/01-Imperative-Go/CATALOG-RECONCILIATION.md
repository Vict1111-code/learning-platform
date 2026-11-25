# Imperative (Go) — Catalog count reconciliation

**Audit date:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Source inventory reconciled at the *file-vs-subject* level. Official Galaxy completeness and any undocumented additional projects remain unverified.

## The disputed numbers are different units

1. **Six main projects** — the original root `README.md` labels Imperative as `Projects: 6`: `go-reloaded`, `ascii-art`, `ascii-art-web`, `groupie-tracker`, `lem-in`, `forum`.
2. **Seventeen nested extensions** — the original subjects under those six parents, each with its own `README.md` and `audit/README.md`.
3. **Twenty-three subject specifications** — six parents plus 17 extensions, now each indexed in `QUESTS.md` and enriched editorially.
4. **Sixty-one *files*** — the old root `README.md` reports `Files: 61` for this category; that label does **not** say subjects or exercises.
5. **Sixty-two** — an earlier planning count stated by the user for the Imperative track. It has **no independently confirmed named list of 62 subjects** in the currently available catalogs. Do not extrapolate 39 missing subjects solely from 62 − 23.

## Current repository tree — auditable counts

The complete nontruncated recursive Git tree of `Vict1111-code/learning-platform@feat/piscine-progressive-quests`, at commit `9de144372294175f81e75ff7e6cacd2550318c07`, contained **68 tracked files** inside `curriculum/01-Imperative-Go/`. They break down as follows:

| File type | Count | Counts as independent subject? |
| --- | ---: | --- |
| Base project `README.md` | 6 | Yes |
| Nested extension `README.md` | 17 | Yes |
| Peer audit `audit/README.md` | 23 | No |
| Additional historical `audit.md` files | 11 | No (legacy audit variants; **not** byte-identical to their canonical audit READMEs) |
| Example `examples/README.md` | 2 | No |
| Example images `.png` | 2 | No |
| Restored ASCII banners `.txt` | 3 | No |
| Shared official `good-practices/README.md` | 1 | No |
| Editorial documents `INDEX.md`, `QUESTS.md`, `VALIDATION.md` | 3 | No |
| **Total tracked files** | **68** | **23 subjects** |

**Important arithmetic observation:** exclude the six files added by this reconstruction (three original banners newly restored, shared good-practices reference, and two new editorial docs `QUESTS.md` and `VALIDATION.md`), and the current inventory yields **62 legacy-category files including `INDEX.md`**. The historical root README reports 61 files, a one-file discrepancy that might reflect its earlier snapshot or counting rules. This does **not** prove the user's separate count of 62 came from that file count; it explains a plausible source of the confusion.

## Verified names and grouping

| Main project | Count including parent | Extensions |
| --- | ---: | --- |
| `go-reloaded` | 1 | None |
| `ascii-art` | 6 | `color`, `fs`, `justify`, `output`, `reverse` |
| `ascii-art-web` | 4 | `dockerize`, `export-file`, `stylize` |
| `groupie-tracker` | 5 | `filters`, `geolocalization`, `search-bar`, `visualizations` |
| `lem-in` | 1 | None |
| `forum` | 6 | `advanced-features`, `authentication`, `image-upload`, `moderation`, `security` |
| **Total** | **23** | **17** |

## Additional audit-file duplication check — 2026-11-05

All 11 legacy `audit.md` files were paired with their corresponding `audit/README.md` files. **None** of the 11 pairs had matching Git blob SHAs. Direct UTF-8 content comparisons likewise found **0 of 11** exact matches, even after trimming leading/trailing whitespace or collapsing whitespace sequences.

Ten variants have minor length differences in this sample; **`forum/image-upload/audit.md` differs materially** from the canonical audit. For the over-20-MB upload check, the legacy file links a specific external JPEG image, while the official `audit/README.md` asks the auditor to select an image over 20 MB. Their relative `good-practices` references also differ. No files have been deleted, merged or automatically deemed duplicates.

**Decision:** Keep the canonical `audit/README.md` files as the verified official source in this reconstruction and preserve `audit.md` as historical alternatives pending provenance review. Never blindly deduplicate based on filenames.

## Source comparison and boundaries of the conclusion

- The project catalog originally states source `Vict1111-code/01edu_public` subjects organized by the Galaxy diagram.
- The official `01-edu/public` has the parent-plus-extension structures for the 23 currently imported subjects; their source and peer-audit README texts have been individually compared in prior batches and documented in [VALIDATION.md](./VALIDATION.md).
- The `Vict1111-code/01edu_public@master` Git tree is much larger than this single track; it contains many subjects, including adjacent Rust, JS and specialization work. Mere existence of a Go subject in the archive does **not** establish Galaxy placement in this particular track.
- The available `INDEX.md` names only six parents, not a purported list of 62 named projects. A definitive 62-subject comparison requires a **named authoritative Galaxy export or catalog**—not just a count. The present evidence supports 23 cataloged/implemented subject folders, **not** 62 verified.
- Physical source folders have not been moved; `QUESTS.md` supplies a dependency-informed navigation overlay, explicitly editorial rather than official unlock order.

## Decision for continuation

- Treat `23/23` as **all currently identified and imported Imperative Go subjects enriched**, not `23/62` certified curriculum coverage.
- Stop describing an unverified **“39 missing subjects”** as a known import gap. Keep `62` documented as an unresolved **planning-number provenance question**.
- Continue the final semantic/source-asset/external-link gates and identify a complete named Galaxy list before adding further subjects to the track. Do not invent or relocate named projects without direct evidence.

## Next concrete checks

1. Validate the 23 local subject and peer-audit paths against the official source trees automatically, including source-text-prefix preservation and verified original asset hashes.
2. Inventory all current learner-facing external links in this track, prioritizing the historic Groupie Tracker Heroku API, SQLite/Docker documentation and Go standard library redirects.
3. Inspect all 11 legacy `audit.md` copies versus the canonical `audit/README.md` files; determine whether they are identical duplicates before removing or labeling them.
4. Compare the original Galaxy image or an official 01edu subject placement export with the 23 names and document any *named* missing subjects.
5. After those checks, update `VALIDATION.md`, `AGENT.md` and CI; only then decide whether to close the track or add projects.
