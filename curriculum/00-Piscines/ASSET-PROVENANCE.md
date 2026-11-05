# Restored assets and provenance — Piscine reconstruction

**Updated:** 2026-11-05  
**Status:** Inventory of assets recovered or substituted while resolving CI's broken local links. This inventory distinguishes exact original Git blobs from public substitutes and purpose-built demo data.

## Original assets restored from `Vict1111-code/Branch-AI`

The following blobs were restored byte-for-byte from the indicated locations in the pre-existing `master` branch:

| Reconstructed asset | Archive source path | Original Git blob SHA |
| --- | --- | --- |
| `piscine-ai/quest-01-python-data-tooling/pandas/data/Ecommerce_purchases.txt` | `subjects/ai/pandas/data/Ecommerce_purchases.txt` | `15fa2909bf0e4f0b8760f2dc1b929a564d70f7e4` |
| `piscine-ai/quest-01-python-data-tooling/pandas/data/iris.csv` | `subjects/ai/pandas/data/iris.csv` | `0a1b2563c703c81f92ce0f78671cc051d798a6f8` |
| `piscine-ai/quest-03-models-and-evaluation-pipelines/pipeline/data/breast-cancer.csv` | `subjects/ai/machine-learning-pipeline/data/breast-cancer.csv` | `0efb95a21c80360be71646b9e49e9e00f4b9d4cb` |
| `piscine-ai/quest-01-python-data-tooling/numpy/data/model_forecasts.txt` | `subjects/ai/numpy/data/model_forecasts.txt` | `fc8bc14c18bc7e00ec536f900e20ad03fbe619d8` |
| `piscine-ai/quest-03-models-and-evaluation-pipelines/time-series/data/AAPL.csv` | `subjects/ai/time-series-with-pandas/data/AAPL.csv` | `270613f496215f05b05cdab7d0135581edd57d4e` |
| `piscine-ai/quest-02-statistical-learning-fundamentals/classification/data/breast-cancer-wisconsin.data` | `piscine/week02/day02/ex05/data/breast-cancer-wisconsin.data` | `a50b76f8b7549a820a1cc68b710f7ff1e668808d` |
| `piscine-ai/quest-02-statistical-learning-fundamentals/classification/data/breast-cancer-wisconsin.names` | `piscine/week02/day02/ex05/data/breast-cancer-wisconsin.names` | `54b59a121c71dfa1e4e3c67ec7d0c8688d7251eb` |
| `piscine-ai/quest-04-deep-learning-foundations/keras-2/auto-mpg.csv` | `subjects/ai/keras-2/auto-mpg.csv` | `ff10b92401533c324dc532c5317433bf908ceefc` |
| `piscine-ai/quest-03-models-and-evaluation-pipelines/backtesting-sp500/results/plots/w1_weekend_plot_pnl.png` | `subjects/ai/backtesting-on-the-sp500/images/w1_weekend_plot_pnl.png` | `61be6a93201aaab01d96bac1c9321226137820b1` |

## Restored from official public 01edu source

- `piscine-ai/quest-05-nlp-and-computer-vision/nlp/resources/tweets_train.txt` — [01-edu/public, subjects/ai/nlp/resources](https://github.com/01-edu/public/tree/master/subjects/ai/nlp/resources), SHA `747021ec23fa30e692d6f4c3161ae68c7bd6ce87`.
- `piscine-rust/quest-03-collections-iteration-and-algorithms/lalgebra_scalar/README.md` — [official 01edu subject](https://github.com/01-edu/public/tree/master/subjects/lalgebra_scalar), with editorial enrichment appended. The original subject was missing from the 88-exercise reconstruction; the current Rust count is 89.

## Public third-party sources and reconstructed samples

- `piscine-ai/quest-01-python-data-tooling/numpy/data/winequality-red.csv` — imported from the publicly accessible [CUNY-CISC-3225 mirror](https://github.com/CUNY-CISC-3225/datasets/blob/main/wine_quality/winequality-red.csv) of the [UCI Wine Quality dataset](https://archive.ics.uci.edu/dataset/186/wine+quality), 1,600 CSV lines. The UCI dataset is CC BY 4.0. This is a public replacement, not a verified SHA match with the missing course asset.
- `piscine-ai/quest-03-models-and-evaluation-pipelines/backtesting-sp500/README.md` — links to the two large CSVs in [elhaouchomar/backtesting-sp500/data](https://github.com/elhaouchomar/backtesting-sp500/tree/main/data) rather than embedding them. Exact equivalence with original course assets remains unverified.
- `piscine-flutter/quest-02-flutter-widgets-and-layout/movie-list/movies.json` — an explicitly **synthetic demonstration fixture** with four records, supplied because no verified official movie dataset could be located. Demo ratings and descriptions are illustrative, not authoritative. The exercise README states this limitation.
- `piscine-js/quest-08-applied-algorithms-and-capstones/filler/audit/README.md` — its missing relative good-practices reference now points to the [verified official 01edu document](https://github.com/01-edu/public/blob/master/subjects/good-practices/README.md).

## Git blob SHA re-verification — 2026-11-05

Compared the complete Git tree on `Vict1111-code/Branch-AI@master` (tree `97c1d1b7030d2e7057d938d4e6ecc8e40fd764fa`) with `Vict1111-code/learning-platform@feat/piscine-progressive-quests` (commit `1d15d34148f4351be7c3665d83a2cb29bebedebb`). Both recursive tree responses were complete (`truncated: false`). **All nine** source-to-reconstructed pairs in the original-assets table above had matching Git blob SHA values (9/9).

This validates byte-for-byte identity for those nine specifically enumerated assets. It does not attest to other files or guarantee that public replacements and synthetic demonstration fixtures match original course data.

## Validation limitations

Passing structural/link CI confirms that documented local targets exist; it **does not** establish that third-party samples are interchangeable with the original assessments, that all external links are live, or that every historical exercise and audit is semantically correct. Source reconciliation and placement checks remain separate tasks.
