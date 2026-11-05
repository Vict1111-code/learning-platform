# Architecture (Piscine Rust)

| Map label | Folder | Has audit | Sub-projects | Notes |
|---|---|---|---|---|
| 0-shell | `0-shell` | yes | job-control, scripting |  |
| multiplayer-fps | `multiplayer-fps` | yes | - |  |
| localhost | `localhost` | yes | - |  |
| rt | `rt` | yes | - |  |
| filler | `filler` | yes | - |  |
| smart-road | `smart-road` | yes | - |  |

## Progressive Rust Architecture path

Follow [QUESTS.md](./QUESTS.md) for the eight source-confirmed subjects. The [source-aware prerequisite matrix](./PREREQUISITES.md) records evidence levels, alternatives and unresolved placement. See the distinctions between the base `0-shell` and its advanced scripting/job-control extensions.

**Verified scope:** Six original parent projects plus two nested extensions = **8 subjects**, not a verified list of 20. The earlier `20` figure is a planning count requiring an authoritative named Galaxy export. The historical root `README.md` separately reports 19 **files** in this category, not 19 subjects.

Original source and peer-audit integrity is checked with [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) and `scripts/validate_architecture_sources.py`. See [VALIDATION.md](./VALIDATION.md) for the current quality-gate record.
