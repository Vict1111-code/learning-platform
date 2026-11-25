# Full-Stack side branch

| Map label | Folder | Has audit | Sub-projects | Notes |
|---|---|---|---|---|
| netflix (read as netfix) | `netfix` | yes | - | Map label looks like "netfix" in the image |
| shop | `shop` | yes | - |  |
| mister-quiz | `mister-quiz` | yes | - |  |
| stock-exchange-sim | `stock-exchange-sim` | yes | - |  |

## Reconstructed learning path

Follow [QUESTS.md](./QUESTS.md) for four source-backed projects, [PREREQUISITES.md](./PREREQUISITES.md) for the cross-language learning and original starter requirements, and [VALIDATION.md](./VALIDATION.md) for source/audit integrity and the now-restored original Stock Exchange Sim fixtures. [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) pins all original statement and audit blobs.

**Scope:** Mister Quiz (PHP/Laravel), Netfix (Python/Django), Shop (Ruby/Rails), and Stock Exchange Sim (compiled-language process scheduling). The historical planning total **nine** is not confirmed as the number of independent source-backed subjects; **four** are verified in this directory.

**Resource verification:** [ASSET-VERIFICATION.json](./ASSET-VERIFICATION.json) records **three verified original ZIP archives**, including Shop's separately validated 118 MB Rails archive, plus the inert quiz SQL seed. [MISSING-EXAMPLES.md](./MISSING-EXAMPLES.md) records the **resolved** original-fixture gap: thirteen exact upstream files restored and SHA-pinned. The [validation report](./VALIDATION.md) documents live HTTP and CI results.

**Latest completion:** All three starter ZIPs passed SHA-256 and ZIP CRC checks; all **13 Stock Exchange Sim original example files** are in this branch with exact official Git blob hashes, protected by the source validator. This does **not** imply any student project has been implemented or passed its peer audit. Official Galaxy node placement remains unverified.
