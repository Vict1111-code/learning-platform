# Artificial Intelligence — Source provenance and version differences

**Checked:** 2026-11-06  
**Current branch:** `feat/piscine-progressive-quests`  
**Authoritative upstream subject collection:** [`01-edu/Branch-AI/subjects/ai`](https://github.com/01-edu/Branch-AI/tree/master/subjects/ai).

## Critical source distinction

The existing five reconstructed top-level subject statements and their canonical local audits were **not exact Git blob matches** to the current official `01-edu/Branch-AI@master` counterparts. Their headings, wording and, in some cases, audit lengths differ. The archived `_from-Branch-AI-repo/` copies likewise use different Git hashes. This is **not a failure of the local preservation check**, but it means we must **not label these five source prefixes current official upstream byte-identical**.

[Source manifest](./SOURCE-MANIFEST.json) records *separate* SHA-1 Git blob fingerprints for the local pre-enrichment READMEs, local audits, preserved local Branch-AI-copy READMEs, and current official source/audit pairs. The validator only enforces the immutability of existing local material. Any later migration from local adapted text back to current upstream should be a **deliberate versioned change** with a visible diff and an independent decision—not a silent rewrite.

## Upstream inventory

The official `subjects/ai/` directory has **22 named subdirectories** in the inspected upstream revision, including these five currently reconstructed project parents: `credit-scoring`, `emotions-detector`, `kaggle-titanic`, `nlp-scraper` and `sp500-strategies`.

Additional **17** official named subdirectories found in that collection:

- `backtesting-on-the-sp500`
- `classification-with-scikit-learn ` (upstream name has a **trailing space**)
- `data-wrangling-with-pandas`
- `forest-cover-type-prediction`
- `keras-2`
- `keras`
- `linear-regression-with-scikit-learn`
- `machine-learning-pipeline`
- `model-selection-methodology`
- `natural-language-processing-with-spacy`
- `natural-language-processing`
- `neural-networks`
- `numpy`
- `pandas`
- `time-series-with-pandas`
- `train-and-evalute-machine-learning-models` (**official spelling**)
- `visualizations`

These are **verified repository directory names**, not yet verified Galaxy curriculum nodes or unlock edges. Some appear preparatory exercises rather than five-project-capstone equivalents, so a flat count of 22 must not automatically be treated as an assessed 22-project capstone track. The older historical planning number **27** has not been reconciled to a complete authoritative list of Galaxy nodes.

## Local supplemental resources and assets

Each local subject has `_from-Branch-AI-repo/` with preserved reference files, and local project-specific assets and audits. These existing resources should remain intact. [VALIDATION.md](./VALIDATION.md) records what has not yet been inspected individually, including data-asset links and potentially missing NLP topic CSV files.

**Decision:** Keep the five existing README original-prefix versions unchanged, add editorial guides separately, protect them with pinned SHA values, and continue source-backed discovery of the remaining seventeen official AI source directories. No unofficial/fabricated project folders should be created from the historical 27 count.
