# Algorithm — Progressive Statistical Reasoning Path

> **Status:** Source-backed editorial order for **four** current verified subjects. The historical planning count of **nine** is **not** a verified local subject count or official Galaxy unlock list. Original instructions and audits remain untouched.

## Foundational preparation

File I/O, arguments, sorting, numeric data handling, floating-point precision, scripting, reproducible tests and mathematical reasoning. The statistics subjects allow **any programming language**; the two Guess It challenges allow **Go, JavaScript, Rust or Python only**.

## Quest 01 — Foundational statistics

1. [Math Skills](./math-skills/README.md) — mean, median, population variance and standard deviation from file input, printed as rounded integers. The official [audit](./math-skills/audit/README.md) compares outputs with `./bin/math-skills` or `./run.sh math-skills` across four datasets.
2. [Linear Stats](./linear-stats/README.md) — zero-based x-index linear regression and Pearson correlation, formatted to **six and ten decimal places**, respectively. The [audit](./linear-stats/audit/README.md) uses `./bin/linear-stats` and four generated datasets.

Linear Stats says “like in the first exercise,” supporting Math Skills as prior conceptual preparation; no claim of an official Galaxy gate is made from that wording alone.

## Quest 02 — Streaming prediction challenges

3. [Guess It 1](./guess-it-1/README.md) — **explicitly applies Math Skills** to predict the next value's range from stdin; uses **Data 1–3** with `big-range`, `average` and `median` baselines (three repeats for each pairing; win at least two).
4. [Guess It 2](./guess-it-2/README.md) — **explicitly applies Linear Stats**, building on the Guess It 1 streaming task; uses **Data 4–5** with `big-range`, `linear-regr` and `correlation-coef` baselines (three repeats per pairing).

The Guess It subjects share the [original tester archive](https://assets.01-edu.org/guess-it/guess-it-dockerized.zip); both require an executable `student/script.sh` callable from the tester root. `nic` is bonus in Guess It 1; `mse` and `nic` are bonus in Guess It 2. The statistics subjects use a different [reference evaluator archive](https://assets.01-edu.org/stats-projects/stat-bin-dockerized.zip).

## Source-aware dependency graph

```text
Math Skills ────────> Guess It 1 (source-explicit)
    |
    +──> Linear Stats ────────> Guess It 2 (source-explicit)
                                   ^
                                   |
                       Guess It 1 streaming experience (recommended)
```

The diagram distinguishes source-explicit named exercise relationships from editorial recommendations; [PREREQUISITES.md](./PREREQUISITES.md) gives each link's evidence tier. The order **Math Skills → Linear Stats → Guess It 1 → Guess It 2** is suitable as a linear course; two independent branches become possible after Math Skills.

## Rules and acceptance status

- [x] Preserve original 01edu subjects and peer audits in existing directories.
- [x] Pin official README and audit blob SHAs for all four projects.
- [x] Enrich all four READMEs with source-specific prerequisites, concepts, milestones, test matrices, caveats and resources.
- [ ] Run repository CI source/structure and regression gates; inspect the result of the committed workflow.
- [ ] Verify reachable external reference tester ZIPs and contents, and all editorial URLs.
- [ ] Reconcile the historical planning count **nine** against a named official Galaxy node list before inventing extra exercises or moving directories.

For progress and outstanding issues see [VALIDATION.md](./VALIDATION.md), the [track index](./INDEX.md) and the [agent handoff](../AGENT.md).
