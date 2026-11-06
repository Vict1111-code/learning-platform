# Stock Exchange Sim — Original audit fixture provenance gap

**Review date:** 2026-11-06  
**Status:** Unresolved original assessment asset gap. This page does **not** replace, manufacture or certify any missing original example inputs.

The current [reconstructed subject](./stock-exchange-sim/README.md) and the [official original 01edu subject directory](https://github.com/01-edu/public/tree/master/subjects/stock-exchange-sim) have only a main README and an `audit/` directory in their inspected directory metadata. The original statement and [original audit](./stock-exchange-sim/audit/README.md) reference additional file paths which were not present in those directory listings. Original text remains unchanged, and the file-preservation validator warns instead of pretending the files exist.

## Missing paths and their role

| Original relative asset | Original audit role |
| --- | --- |
| `examples/simple/simple` and `examples/simple/simple.log` | Simple finite scheduling plan and recorded checker trace |
| `examples/build/build` and `examples/build/build.log` | Parallel resource-constrained cabinet building and valid checker trace |
| `examples/seller/seller` and `examples/seller/seller.log` | Repeated processes maximizing an output stock, plus valid checker trace |
| `examples/fertilizer/fertilizer` | Self-sustaining process sequence, including fractional waiting-time test |
| `examples/errors/error1` | Malformed unnamed process |
| `examples/errors/error2` | Missing process definitions |
| `examples/errors/error3` | Invalid optimize declaration |
| `examples/checkererror/testchecker` and `examples/checkererror/testchecker.log` | Resource-overcommit invalid trace rejected by checker |

The upstream statement includes some **inline example content**, but an inline example is not evidence that a particular externally referenced fixture file exists. It would be possible to author an independent *illustrative* test separately, clearly marked as editorial, but such files **must not be described as restored original official fixtures**.

## Required restoration procedure

1. Locate the missing files in an official `01-edu` source branch, official asset package, or an authenticated Galaxy artifact.
2. Record canonical repository URL, commit/ref, exact paths and Git blob SHA-1 or downloadable asset SHA-256 for every recovered file.
3. Compare with the original README/audit references, including cycle numbers, error cases and checker traces. Do not rely on a third-party learner solution as proof of official test expectations.
4. Commit recovered original fixtures without edits, pin hashes in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) and extend the structural validator's required fixture roster.
5. Until official provenance is established, keep the warnings visible and **do not certify runnable original example-based acceptance tests**.

## Independent checks still possible

Learners can test their own input grammar, multiple parallel processes, stock reservation at process start, finite resource exhaustion, cyclic termination under a wall-clock bound, malformed-process rejection and checker replay against self-authored configurations. These are **implementation exercises**, not substitutes for recovered canonical audit assets.

See [VALIDATION.md](./VALIDATION.md) and [ASSET-VERIFICATION.json](./ASSET-VERIFICATION.json) for the separate verification state of the other original framework downloads.
