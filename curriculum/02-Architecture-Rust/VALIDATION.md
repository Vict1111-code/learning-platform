# Architecture (Rust) — Incremental validation report

**Date:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Scope:** Eight currently identified subjects. An enriched README is a study guide, not a completed Rust implementation.

## Verified source inventory

- **Six parent projects:** `0-shell`, `localhost`, `filler`, `smart-road`, `rt`, `multiplayer-fps`.
- **Two extensions:** `0-shell/scripting`, `0-shell/job-control`.
- **Eight original instruction files and eight original canonical peer audits** were independently fetched and compared with the corresponding `01-edu/public@master/subjects/<path>/README.md` and `audit/README.md`: **16/16 exact string matches before editorial changes**.
- Original ray-tracing image `rt/raytrace.png` matches the official Git blob SHA `891bdfe56a2586a7156ffd80f415d5de75a22b71`.
- Historical root README lists **6 Architecture projects and 19 files**; the earlier planning figure **20** is not yet supported by a named list of 20 individual subjects. Do not infer twelve actual missing project names.

## Progressive quest structure

Created [QUESTS.md](./QUESTS.md), grouping the eight projects into six editorial quests: shell foundation and extensions, low-level HTTP, grid algorithms, traffic simulation, ray tracing and UDP multiplayer architecture. Original project directories were **not** moved.

**Source contract caveat:** Original `0-shell` prohibits external-binary execution and excludes pipelines/redirection from the base requirements, whereas the original job-control extension examples include background external commands and redirection. This discrepancy is explicitly labeled in the quest guide and extension guidance; it must not be concealed by changing the original text or audit.

## First editorial enrichment batch

| README | Original task and audit | Enriched guidance |
| --- | --- | --- |
| `0-shell` | Exact original text | File operations, Rust ownership/errors, command dispatcher, forbidden external-binary shortcut, CLI test cases |
| `0-shell/scripting` | Exact original text | Script syntax, control flow, variables, source-required `create-dir` example and audit scenarios |
| `0-shell/job-control` | Exact original text | Process groups, jobs, signals, suspension, foreground/background lifecycle, audit-specific command behavior |

The three guides were appended *after* the unaltered historical statements; the original peer audits were not changed. **3/8** subject READMEs currently enriched; **5** base project READMEs remain.

## Automated original-source integrity gate

- [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) records official Git blob SHAs for eight project statements, eight canonical audits and one ray-tracing image, pinned to the `01-edu/public@master` tree `cf255dd85e85da3dfd55aee4873c89b25c14b04c`.
- `scripts/validate_architecture_sources.py` checks official README bytes before the clearly separated editorial guidance and checks canonical audit and asset bytes without network access.
- The script was added to `.github/workflows/validate-curriculum.yml`; [GitHub Actions run 41965484737](https://github.com/Vict1111-code/learning-platform/actions/runs/41965484737) **passed** with the gate enabled.

## Not yet certified

- [ ] Enrich `localhost`, `filler`, `smart-road`, `rt`, `multiplayer-fps` with project-specific concepts, milestones, test cases and learning resources.
- [ ] Add Architecture-specific **structural** coverage (the current new checker covers original/source hashes, not every relative link or required learning section).
- [ ] Inventory and individually verify modern external links; retain historical source URLs verbatim.
- [ ] Check the historical `0-shell/job-control/audit.md` and `0-shell/scripting/audit.md` legacy variants for differences from the canonical audits.
- [ ] Fully review dependency/placement semantics and source asset requirements for all projects; determine whether a named official Galaxy listing supports the older planning count of 20.
- [ ] No Rust shell, HTTP server, raytracer, traffic simulator, or game program was built or run for this reconstruction.

## Next batch

Audit and enrich `localhost` and `filler` individually, then progress to simulations and real-time networking projects. Preserve original source/audits and keep `../AGENT.md` updated after every implementation batch.
