# Architecture Outer Branch — Prerequisites and original contract evidence

Prerequisites below are **technical recommendations**, not verified official Galaxy unlock requirements.

| Project | Source-required language or technology | Suggested preparation |
| --- | --- | --- |
| [wget](./wget/README.md) | Compiled language (original examples use Go); HTTP downloads, flags, concurrent requests, mirroring | URL parsing, client streams, file permissions, path normalization, HTML/CSS resource resolution, concurrency |
| [System Monitor](./system-monitor/README.md) | **C++**, provided Dear ImGui + SDL2 starter, Linux `/proc` | C++ compilation, memory management, filesystem parsing, GUI render loop, Linux process/CPU/network counters |
| [Core War](./corewar/README.md) | **Any compiled language**; standard library; assembler **plus** virtual machine | Parsing, big-endian encoding, arena memory, instruction descriptors, deterministic scheduling, error detection |
| [Zappy](./zappy/README.md) | TCP server and real-time world, autonomous client and GUI; client/graphic languages selectable | Sockets, multiplexing, buffered event loops, synchronized game state, finite-state agents and deterministic integration tests |

## Original source and audit caveats

- **wget:** The original sample downloads reference older URLs which may disappear. The mirror operation must respect bounded scope and access permissions; test against owned/local servers rather than arbitrarily crawling websites.
- **System Monitor:** The original audit checks `/proc/acpi/ibm/thermal`, a hardware-specific path that many legitimate Linux systems lack. This is an environmental limitation; preserve original text but document realistic sensor fallback.
- **Core War:** The official `data/playground.zip` is now present and source-Git-SHA/ZIP-CRC verified **without executing its reference binaries**. The included `playground/players_src/` folder has an `invalid/` subtree, but the audit's `players_src/valid` path and `ameba.s` were not confirmed as matching paths. Reconcile official assessor expectations before claiming runnable reference-test parity. See [COREWAR-PLAYGROUND-MANIFEST.json](./COREWAR-PLAYGROUND-MANIFEST.json).
- **Zappy:** Original progression text says an incantation starts when at least two players are present, while the resource table lists one player for the first level-up. This is a genuine original-source ambiguity to flag, not silently rewrite. The canonical audit's `siege` load test may only be used against infrastructure the tester owns.

## Skill progression and placement

The four quests are a **pragmatic skill sequence**, not a mandatory prerequisite chain established by the original statements. The earlier planning label **14** is not evidence that precisely ten additional independent subjects are missing. Reconcile only from an authenticated official Galaxy node/edge export or official named track listing.
