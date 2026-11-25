# Stock Exchange Sim — Former example-fixture gap (resolved)

**Updated:** 2026-11-06  
**Current status: All 13 original assessment files restored and Git SHA verified.**

This file is retained under its historical name so older curriculum handoffs and links still work. Earlier reviews mistakenly concluded that the [official source directory](https://github.com/01-edu/public/tree/master/subjects/stock-exchange-sim) contained only `README.md` and `audit/`. A deeper inspection of the **official `examples/` subtree** on 2026-11-06 revealed six original directories and thirteen fixture files. The prior "missing" diagnosis is now **superseded**.

## Exact official assets restored

| Original path, relative to `stock-exchange-sim/` | Official Git blob SHA |
| --- | --- |
| `examples/build/build` | `ecd4e21b6623b4c63fd0cdae4a21e07a48483075` |
| `examples/build/build.log` | `bf8b2ba803749620bce562914ab0a07795c8d7c1` |
| `examples/checkererror/testchecker` | `ecd4e21b6623b4c63fd0cdae4a21e07a48483075` |
| `examples/checkererror/testchecker.log` | `f53865ca319ae1c361ec1d8455aaae36b77b6aeb` |
| `examples/errors/error1` | `3b498fb3485a879e4122da562e57d84bfce0f3f8` |
| `examples/errors/error2` | `2339269ccad23d3fef463bd26a99673a9c67efd1` |
| `examples/errors/error3` | `f37aba7f3770facde1d44a9739db0c450fbf3e34` |
| `examples/fertilizer/fertilizer` | `8e11bf5d909b621dbb4651dbcec6d414bdc09b3d` |
| `examples/fertilizer/fertilizer.log` | `825dd3ffa82bb3e91d3cd9e1517eedfdf68b71bc` |
| `examples/seller/seller` | `e031baa7c96c20bd3c6ec5b219de3631ff352748` |
| `examples/seller/seller.log` | `06a140043c0536353edb20242c789204e079636c` |
| `examples/simple/simple` | `cbf68a8f61c0d468a832a1bd222555f0bfbf6fb9` |
| `examples/simple/simple.log` | `a721ede6c9145e7f847d2450c1aa7144376a8432` |

**Recovery method:** Twelve small original files were copied from `01-edu/public@master/subjects/stock-exchange-sim/examples/` through authenticated GitHub tooling and independently verified by the reconstructed repository's GitHub directory listing. The **2,164,755-byte** `fertilizer.log` exceeded the connected text reader's usable file content; a controlled [GitHub Actions restoration](https://github.com/Vict1111-code/learning-platform/actions/workflows/restore-stock-exchange-fixture.yml) downloaded the original file, checked its exact byte count and **`git hash-object` SHA**, then committed it to the feature branch. Its job completed successfully and the resulting repository tree independently reports the expected SHA.

All thirteen original file paths and expected Git blob SHA values are pinned in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) and enforced by `scripts/validate_full_stack_side.py`. Three regression tests now ensure fixture tampering, removal of the large fertilizer log, and same-count fake fixture roster substitutions fail CI.

## Remaining scope

The canonical example inputs/logs are **present and source-verified**, so the old missing-file warnings for `examples/` should no longer occur. **No student stock-scheduler/checker implementation has been compiled or executed**, and restoring input files does not mean a learner has passed the original audit.

The historical **nine-project planning count** and official Galaxy unlock edges remain unverified. The four verified parent subjects are still [Mister Quiz](./mister-quiz/README.md), [Netfix](./netfix/README.md), [Shop](./shop/README.md) and [Stock Exchange Sim](./stock-exchange-sim/README.md).
