# Architecture Outer Branch — Original source and audit validation

**Review date:** 2026-11-06  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Four exact-upstream project statement/audit pairs and their supporting assets confirmed; four learning supplements appended. CI and live external resources require separate verification.

| Project | Original README SHA-1 | Canonical audit SHA-1 |
| --- | --- | --- |
| Core War | `2196a46ead751cbe7b739408d4ef44685460d5cd` | `54830f2c365e2f4940b4596d50a8b88d0ac8c031` |
| System Monitor | `98f2444749ea26ff7afdf5b18394382e9e0460a7` | `f984c416b528a897cfb5715d02ee6a2a5f252e8f` |
| wget | `a4365b623351e0fe522901063019e896d6cdb96e` | `72bccfe99126c930282c2236f43c681f372ba19f` |
| Zappy | `1b3acefab96c250d02bd59af57f4e174e7113eba` | `083f7c53ec471bb495ccb08f2a95d88f3c33a7eb` |

**Source comparison:** Direct fetches of official `01-edu/public@master/subjects/[name]` and reconstructed project files confirmed **8/8 original README/audit exact matches** before enrichment. After enrichment, all **four original README prefixes** were directly compared against upstream and remained exact; each has precisely one marked reconstruction guide and all **six mandatory guide headings**.

**Supporting files:** The five original local assets in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) are `corewar/data/config.md`, `system-monitor/{mem,network,system}.gif` and `zappy/sound.png`. Their original Git hashes are pinned for ongoing checks.

## Source-specific acceptance

Core War requires distinct assembler and VM binaries, big-endian byte format, deterministic cycles, champion parsing and reference-comparison audit. System Monitor requires modifying the C++/SDL2/ImGui starter rather than inventing a replacement GUI. wget includes progress, bounded download rates, background logging, concurrent `-i` and site mirroring. Zappy requires TCP server, autonomous clients and a graphics client, with timing, evolution and resource-scarcity semantics.

## Outstanding checks

1. Wire a strict script/CI gate to verify exact original README prefixes, canonical audits, original asset hashes, complete guide headings and correct new relative links.
2. Inventory and check live learning/resource URLs; inspect original starter archives as **data only** with bounded downloads.
3. Inspect original Core War playground/champion paths; do not pretend absent referenced files exist or certify binary comparisons without the official fixtures.
4. Verify official Galaxy node order and historical planning count **14** from authoritative graph evidence.

No learner-written programs were compiled, executed or graded. This is **curriculum-source integrity and instruction enhancement**, not an assessment pass.
