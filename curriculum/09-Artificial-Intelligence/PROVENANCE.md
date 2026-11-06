# Artificial Intelligence — Upstream provenance and version controls

**Verified:** 2026-11-06  
**Official upstream:** [01-edu/Branch-AI — subjects/ai](https://github.com/01-edu/Branch-AI/tree/master/subjects/ai)  
**Exact import commit:** `97c1d1b7030d2e7057d938d4e6ecc8e40fd764fa`  
**Feature branch:** `feat/piscine-progressive-quests`

## Complete original subject inventory

All **22 named directories** from the official upstream `subjects/ai` tree are now represented under this track, with their original instructions, audits and supplied assets preserved in one of two provenance tiers.

| Provenance tier | Subjects | Preservation contract |
| --- | ---: | --- |
| **Source-exact official** | **17** (three initial foundations + fourteen newly restored subjects) | Exact original README prefix and peer-audit Git SHA; all official accompanying files preserved and pinned |
| **Historical local adaptation** | **5** (`credit-scoring`, `emotions-detector`, `kaggle-titanic`, `nlp-scraper`, `sp500-strategies`) | Immutable existing local statement/audit bytes, preserved original reference-copy files and **separate current-upstream hashes** |

The five adapted subject and audit versions **are not byte-identical** to the current official `01-edu/Branch-AI@master` versions. Do not describe those five as currently official-byte-exact or silently replace them. The track's [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) records all **22** identities, both provenance tiers, and **44** Git-SHA-pinned supporting files.

## Fourteen-subject restoration

The previously missing fourteen official subject trees were imported using [scripts/import_remaining_ai.py](../../scripts/import_remaining_ai.py) and [the GitHub Actions import workflow](https://github.com/Vict1111-code/learning-platform/actions/runs/42224892020). The workflow cloned the actual upstream commit, copied the complete source trees including original audits, binary pictures, larger animations and data, verified exact original prefixes and every supplied file against the official bytes, then committed all fourteen with **separate six-section editorial guides**.

The official source directory `classification-with-scikit-learn ` ends with a **trailing space**. For compatible filesystem/navigation handling, the local directory is `classification-with-scikit-learn`. The import manifest [NEW-OFFICIAL-SUBJECTS.json](./NEW-OFFICIAL-SUBJECTS.json) pins both literal directory names and every original Git blob SHA. Likewise, `train-and-evalute-machine-learning-models` intentionally retains the original misspelling; do not silently rename source IDs.

## Exact official subjects and levels

Foundational numerical/data subjects: `numpy`, `pandas`, `visualizations`, `data-wrangling-with-pandas`, `time-series-with-pandas`.

Supervised learning/evaluation: `linear-regression-with-scikit-learn`, `classification-with-scikit-learn`, `train-and-evalute-machine-learning-models`, `machine-learning-pipeline`, `model-selection-methodology`.

Deep learning and language: `neural-networks`, `keras`, `keras-2`, `natural-language-processing`, `natural-language-processing-with-spacy`.

Official source-backed capstones: `forest-cover-type-prediction`, `backtesting-on-the-sp500`.

Adapted local capstones: `credit-scoring`, `emotions-detector`, `kaggle-titanic`, `nlp-scraper`, `sp500-strategies`.

Some are multi-exercise day projects and others are standalone capstones. **Twenty-two source directory names are not proof that the official Galaxy contains exactly 22 nodes**, nor that the historical planning estimate of **27** is accurate. An authoritative Galaxy node-and-edge export is still required to certify actual unlock rules.

## Integrity versus learner outcomes

[The AI source validator](../../scripts/validate_ai_branch.py) enforces the exact 22-subject roster, five historical local versions, 17 source-exact statement/audit pairs, **44 binary/text source asset hashes**, mandatory editorial guide headings and valid new local links. The validator intentionally leaves historical local source links untouched, including two existing `nlp-scraper` missing BBC CSV links.

This work establishes **authenticity and documentation completeness**, not student program correctness. No model training, Kaggle submission, financial backtest, CNN inference, installed dependency runtime or end-to-end original peer audit was executed during restoration. Live URL validation, external datasets and source-by-source semantics are separate acceptance gates.

See [QUESTS.md](./QUESTS.md) for the recommended educational order, [PREREQUISITES.md](./PREREQUISITES.md) for learning dependencies, and [VALIDATION.md](./VALIDATION.md) for test evidence.
