# Algorithm — Source-Based Prerequisite Matrix

> Current catalog: **four actual original subject/audit pairs**. This is not verified Galaxy metadata.

| Subject | Prerequisite | Evidence tier | Required interpretation |
| --- | --- | --- | --- |
| [Math Skills](./math-skills/README.md) | CLI file I/O and elementary arithmetic | Technical preparation | Any language; population data, mean, median, variance, SD, rounded integers |
| [Linear Stats](./linear-stats/README.md) | [Math Skills](./math-skills/README.md) and algebra | Prior-exercise context and technical preparation | X is line index starting at zero; regression 6 decimals, Pearson coefficient 10 |
| [Guess It 1](./guess-it-1/README.md) | [Math Skills](./math-skills/README.md) | **Source-explicit** (“implement the math-skills exercise into this one”) | Streaming input; interval output; Data 1–3; source-prescribed packaging |
| [Guess It 2](./guess-it-2/README.md) | [Linear Stats](./linear-stats/README.md); Guess It 1 recommended | **Source-explicit** for Linear Stats; prior task context for Guess It 1 | Streaming prediction with regression/correlation; Data 4–5 |

**Do not confuse conceptual sequencing with a certified Galaxy gate.** The source explicitly names Math Skills and Linear Stats predecessors, but authoritative Galaxy node ordering/placement is not yet validated.

## Source and audit-specific distinctions

The statistics exercise statements permit **any language** and are evaluated with the separate statistical executable archive. The Guess It subjects permit only **Go, JS, Rust or Python**, require an executable `student/script.sh` and are ranked on correct, tight prediction intervals against named baseline strategies. An output range is not a uniquely determined right answer.

**Mathematical edge cases:** Values on the x-axis of Linear Stats are **line numbers**, not the input numbers; Pearson correlation for constant data is undefined. Math Skills describes population data but leaves exact half-way rounding behavior to tester comparison.

## Open verification

The two original tester ZIPs need real network/asset verification; editorial resource links also require HTTP checks. The planned count of nine subjects requires confirmation against named official Galaxy nodes; do not fabricate five missing local subjects.
