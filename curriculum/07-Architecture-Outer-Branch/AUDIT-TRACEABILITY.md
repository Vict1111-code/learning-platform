# Architecture Outer Branch — Requirement-to-audit traceability

**Inspected:** 2026-11-06  
**Evidence:** Four unchanged original statements and four canonical audits from [01-edu/public](https://github.com/01-edu/public/tree/master/subjects). This matrix is **a textual semantic comparison**, not evidence that a learner's implementations were built or passed. Original statements/audits are authoritative and remain unedited.

**Coverage classes:** **Explicit** = audit directly asks to demonstrate the requirement; **Partial** = audit samples part of a broader statement; **Not explicit** = the requirement appears in the original statement but was not found as a dedicated audit question; **Conflict / portability** = original-audit wording, environment or source text needs a recorded interpretation. Absence of an explicit audit check does **not** make a statement requirement optional.

## wget — HTTP downloader and mirroring

| Statement requirement | Audit evidence / procedure | Coverage | Learner test recommendation |
| --- | --- | --- | --- |
| Download arbitrary HTTP/HTTPS file | Download sample JPG, old Go release and user-chosen file | Explicit | Serve known bytes using a local HTTP fixture and compare file hashes |
| Timestamp, 200 status, path, bytes and progress | Original audit asks for start/end format, response status, file size, speed/time/percentage | Explicit | Test response with and without Content-Length, non-200 status and network interruption |
| Custom name via `-O` | `-O=test_20MB.zip` reference | Explicit | Verify final pathname, content checksum and overwrite handling |
| Custom directory via `-P` | `-O` + `-P` combined reference | Explicit | Check path expansion, missing directory and traversal protection |
| Download throughput limit `--rate-limit` | Three nominal limits: 300k, 700k and 2M | Explicit | Controlled delay/clock measurements; report overhead and k/M units |
| Concurrent URL list `-i` | Three sample ZIP URLs, asks simultaneous downloads | Explicit | Run parallel local endpoint, include failure in one request and deterministic outputs |
| Background `-B` with `wget-log` | Audit checks immediate output, quiet terminal and log layout | Explicit | Demonstrate actual background behavior without leaving uncontrolled orphan processes |
| `--mirror` with offline HTML assets | Multiple sample sites tested manually in browser | Explicit | Test a **locally owned** site with relative HTML/CSS links and recursive depth |
| Excluded file suffix and directories | Audit checks `--reject=gif`, `-X=/img`; statement also illustrates `-R=jpg,gif` | **Conflict / syntax** | Confirm whether `--reject` and `-R` are both accepted aliases; preserve both original examples |
| `--convert-links` | Audit opens one mirrored site offline with the flag | Partial | Assert rewritten HTML/CSS links point to files that actually exist |
| Authorization, redirect loops, dangerous paths and crawler safety | No detailed audit boundary cases | Not explicit | Test redirects, path collision, cyclic links and same-origin/robots constraints on controlled site |

**Notable source-to-audit issues:** Source uses the invalid demonstrative `https://some_url.ogr/file.zip`; audit includes `https://link_of_your_choice.com` as a **placeholder**. Historic `pbs.twimg.com` and `golang.org` references may redirect or change; a network success does not mean test bytes match old examples. The original audit's reference to `-R`/ `--reject` differs from one part of the statement; record whichever aliases are implemented and ask the assessor if required.

## System Monitor — provided C++/Dear ImGui starter

| Statement requirement | Audit evidence / procedure | Coverage | Learner test recommendation |
| --- | --- | --- | --- |
| Reuse C++ starter with SDL2, Dear ImGui backend | Audit starts the application; does not independently inspect source provenance | Partial | Confirm starter file tree, build configuration and C++ implementation |
| OS, user, hostname, tasks and CPU model | Audit compares `who`, `hostname`, `top`, `/proc/cpuinfo` | Explicit | Read same host namespace; snapshot volatile task counters |
| CPU/fan/thermal graphs with pause, FPS and y-scale | Audit examines each tab, graphs and sliders | Explicit | Verify pause truly freezes samples; scaling and FPS remain bounded |
| Thermal sensor reads | Audit compares `/proc/acpi/ibm/thermal` and heat increase | **Portability** | This hardware-specific path often does not exist; detect absence and use another real sensor if available, document environment |
| RAM/SWAP/disk usage | Audit compares `free -h`, `df -h /` | Explicit | Normalize page/byte units and include kernel cache distinctions |
| Process table PID/name/state/CPU/memory | Audit compares to `top`, checks filter and three-row selection | Explicit | Account for sampling interval and PID churn; handle inaccessible processes |
| Network interface addresses | Audit checks `ifconfig` and local interface list | **Portability** | `ifconfig` may be absent; compare with `ip addr` and same network namespace |
| Network RX/TX bytes and graphs | Audit checks `/proc/net/dev`, visual activity during network load | Explicit | Verify byte deltas, counter reset and unit conversion |
| GUI responsiveness, missing sensors and file read races | No dedicated long-running stress/negative-path audit | Not explicit | Test periodic refresh with missing files, malformed counters, no GPU and multiple interfaces |

**Starter acceptance:** The original [System Monitor ZIP](https://assets.01-edu.org/system-monitor/system-monitor.zip) was checked as **inert bytes** in the live audit. It contains `system-monitor/main.cpp`, `system.cpp`, `mem.cpp`, `network.cpp`, `header.h`, `Makefile` and the Dear ImGui/SDL/OpenGL source subtree (30 entries total). **CRC success is not evidence of build compatibility or GUI functionality.** Original GIFs remain byte-preserved.

## Core War — assembler, champion and virtual machine

| Statement requirement | Audit evidence / procedure | Coverage | Learner test recommendation |
| --- | --- | --- | --- |
| Compiled-language, standard-library-only tools | Audit asks for binaries, crashes and memory leaks | Partial | Verify no parsing library and memory sanitizer/leak results |
| Assembler no-arg help, nonexistent file | Original audit runs both cases | Explicit | Check nonzero exit, stderr and absence of created `.cor` |
| Reject invalid syntax and champion files | Audit compiles official `players_src/invalid` and checks no output | Explicit | Test unknown opcode, label errors, register bounds and malformed operands |
| Assemble valid `.s` files in big-endian `.cor` | Audit compares output to playground's `asm_ref` using `diff`/`hexdump` | Explicit | Compare every binary byte, signed/unsigned offsets and header fields |
| Virtual machine bad signatures/sizes | Audit tests nonexistent path but not each corrupted-header category | Partial | Separate tests for signature, size mismatch, oversized/truncated files |
| VM accepts up to four players, evenly spaced arena | Audit uses four valid players for dump | Partial | Check placement, wraparound, zero/carry registers and 1–4 players |
| Cycle-cost scheduling, invalid instructions, fork ordering | No dedicated audit step for each of these rules | Not explicit | Differential test VM cycle-by-cycle with reference implementation |
| Memory dump `-d 10` 32 bytes per row | Audit directly checks dump and player greeting | Explicit | Snapshot byte-exact dump and total lines |
| `live` state, termination, deterministic winner | Audit checks games against ameba in both orders, but not all liveness edge cases | Partial | Test missing live, repeated live, finite stop and process starvation |
| Disassembly, arithmetic macros and GUI | Listed under bonus audit | Bonus | Keep optional; not required for minimal original acceptance |

**Confirmed reference archive:** `corewar/data/playground.zip` has a source-matching Git blob SHA, full CRC, 60 entries, reference `asm_ref` and `vm_ref`, and sample champion files under `playground/players_src/`. **The audit's `players_src/valid` and `ameba.s` file paths are not confirmed as matching files inside the verified ZIP**. The original Core War README embeds an `ameba` program example; that is not proof of an independently provided `ameba.s` fixture. Ask assessors for the intended arrangement; never label hand-created files as original official fixtures.

## Zappy — network world, autonomous client and renderer

| Statement requirement | Audit evidence / procedure | Coverage | Learner test recommendation |
| --- | --- | --- | --- |
| TCP server CLI flags, greeting and port binding | Audit checks usage, `WELCOME`, occupied port | Explicit | Test malformed arguments, reuse address and zero-port rejection |
| Nonblocking multiplexed ordered commands and no `exec*` | Audit checks forbidden exec and survives brief `siege` test | Partial | Simulate many real TCP clients; test bounded queues, no event-loop starvation |
| Separate autonomous AI client | Audit checks connection/invalid team, observes play | Partial | Verify the agent makes decisions without human input, handles disconnects and 10-request bound |
| Separate graphical client | Audit checks map, hover/click cell/player and sound visualization | Explicit | Confirm updates use server truth and remain synchronized across users |
| Torus wrap, visibility by level and action timing | Audit observes starvation, vision, wrap and timing | Explicit | Tick-level deterministic tests for each facing direction and world edge |
| Food and resource generation/counting | Audit checks six stone names, 10 initial food, 126 time-units/food | Explicit | Test placement invariants and no duplicate impossible stone configuration |
| Level ritual participant/resource table | Audit explicitly checks ritual **as stated in source table** | **Conflict** | Table allows one player for 1→2; source prose says two or more are needed to start; seek official ruling before enforcing one side |
| Broadcast, direction code and player kick/fork | Audit checks broadcast directional format and ship/fork concept | Partial | Verify coordinate transforms, kick side effects, full inventory and slot occupancy |
| Team victory when 6 level-8 players exist | Statement requires six winners; audit observes evolution but has no explicit terminal victory scenario | Not explicit | Simulate six eligible team members and assert one winner/end state |
| HTTP load tool `siege -b 127.0.0.1:8080` | Audit asks to use it on a raw TCP server | **Tool mismatch** | Siege is primarily an HTTP load tester; a TCP protocol-specific load generator is more diagnostic. Never test third-party hosts |

**Important audit gap:** The Zappy server protocol, AI strategy and GUI can only be called functionally verified after **running a learner implementation**. This documentation pass did not run any student server, socket client or GUI.

## Review result

| Original project | Statement / audit compared | Confirmed assessment risks |
| --- | --- | --- |
| wget | Yes | Reject flag aliases, historical remote fixtures, crawler scope |
| System Monitor | Yes | Host-dependent thermal sensor and legacy `ifconfig` |
| Core War | Yes | Official archive present, but audit's named valid/ameba paths need clarification |
| Zappy | Yes | One-vs-two-player ritual contradiction and `siege`/TCP mismatch |

The matrix records original-source semantic matches, partial coverage, and contradictions. It **does not grade any implementations**. Do not modify the official statement/audit bytes to address disagreements; seek canonical assessor clarification or record an editorial test alternative, explicitly labeled as such.

## Exact source-vs-archive follow-up — 2026-11-06

The [automated read-only archive inspector](../../scripts/audit_architecture_outer_open_questions.py) has now listed the original Core War `playground.zip` contents, detecting **56 regular file entries among 60 ZIP entries**, `playground/asm_ref`, `playground/vm_ref`, and **seven invalid fixtures** under `playground/players_src/invalid/` (**six `.s` and one `.k`**). It detected **zero entries** under `playground/players_src/valid/` and **zero files named `ameba.s`**. There are many top-level `playground/players_src/*.s` examples, but classifying them as the official `valid/` set would require assessor approval. The original [Core War playground-addition commit](https://github.com/01-edu/public/commit/100a80d975227e8b5d41e0550f051ade075abf28) supports the authenticity of the ZIP, **not** a solution to this path mismatch.

For Zappy, the script extracted the literal first table row—`|  1-2  |         1         |  1   | ... |`—and separately confirmed the original statement's two-player prose and the audit's instruction to follow the table. Git history review did not identify an authenticated erratum resolving this contradiction. The questions and reproducible acceptance scenarios are in [ASSESSOR-CLARIFICATIONS.md](./ASSESSOR-CLARIFICATIONS.md). No official original text or canonical peer audit has been changed.
