# Quest 08 — Consolidation and Additional Challenges

**Status:** provisional grouping pending cross-quest relocation audit. The recommended order below is based on prerequisites, not alphabetical directory names or the official 01edu unlock order.

## Prerequisites

Complete the Go fundamentals, strings and runes, slices and higher-order operations quests. Be comfortable with loops, string output, sorting, comparator callbacks and integer ordering.

## Learning objectives

Reinforce string-slice output, in-place ASCII string sorting, custom comparison functions and median selection. Understand differences between fixed-order sorting and comparator-driven sorting.

## Recommended exercise sequence

1. [`printwordstables`](./printwordstables/README.md) — print each string-slice element on a separate line.
2. [`sortwordarr`](./sortwordarr/README.md) — sort a string slice in ascending ASCII order.
3. [`advancedsortwordarr`](./advancedsortwordarr/README.md) — sort using a supplied comparator function.
4. [`abort`](./abort/README.md) — select the median from five integer arguments.

## Quest placement assessment

| Exercise | Better conceptual fit | Reason |
| --- | --- | --- |
| `printwordstables` | Quest 03 — Strings and Runes | Uses slice output and follows `splitwhitespaces` |
| `sortwordarr` | Quest 04 — Slices and Higher-Order Operations | Extends `sortintegertable` to strings |
| `advancedsortwordarr` | Quest 04 — Slices and Higher-Order Operations | Depends on `sortwordarr`, `compare` and comparator callbacks |
| `abort` | Quest 04 — Slices and Higher-Order Operations | Reinforces sorting and selection of the middle integer |

**Editorial decision:** Do not physically relocate these directories until a link-preserving tree move can be validated against all source files, audits and quest indexes. The present folder is a temporary consolidation category, not an intended permanently advanced milestone.

### Source and dependency verification (2026-11-05)

All four historical instruction blocks were individually compared, after trimming only trailing whitespace, against the `01-edu/public@master/subjects/<exercise>/README.md` source: **4/4 exact matches**. No `audit/README.md` was found at those four official source paths; this is *not* evidence that no private 01edu grading criteria exist.

- **`printwordstables`**: Requires a string slice and uses `SplitWhiteSpaces` in its usage driver. Conceptual prerequisite: Quest 03 `splitwhitespaces`. Suggested placement: after that exercise.
- **`sortwordarr`**: In-place ASCII string sorting, extending earlier `sortintegertable`. Suggested placement: Quest 04 after the integer-sorting exercise.
- **`advancedsortwordarr`**: Higher-order comparator; its example explicitly uses `piscine.Compare` (Quest 03). Suggested placement: Quest 04 after `sortwordarr`, once comparator function types have been introduced.
- **`abort`**: Median selection of five integers, *not* aborting a process; requires comparison and ordering but **does not require a slice parameter**. It can follow sorting fundamentals in Quest 04, though a short decision/selection challenge in Quest 02 is another defensible placement.

The **conceptual** prerequisites are now reviewed; physical directory moves are **not implemented**. Keep this quest until cross-directory links, preservation and authoring/index changes can be validated as one migration.

## Completion criteria

- [ ] Meet each original function signature and stated behavior.
- [ ] Demonstrate correct empty/singleton behavior for slice tasks.
- [ ] Test mixed-case/digit sorting and duplicate values.
- [ ] Explain comparator behavior and why median selection returns the middle value after ordering.
- [ ] Consult the original audits where available.

## Learning resources

- [A Tour of Go — Slices](https://go.dev/tour/moretypes/7)
- [Go specification — Function types](https://go.dev/ref/spec#Function_types)
- [Go specification — Comparison operators](https://go.dev/ref/spec#Comparison_operators)
- [Go slices.SortFunc reference](https://pkg.go.dev/slices#SortFunc)
