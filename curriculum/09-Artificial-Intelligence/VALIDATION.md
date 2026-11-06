# AI Branch — Source preservation and reconstruction validation

**Date:** 2026-11-06  
**Branch:** `feat/piscine-progressive-quests`

## Verified original local inventory

Five adapted existing source/audit pairs: `credit-scoring`, `emotions-detector`, `kaggle-titanic`, `nlp-scraper`, `sp500-strategies`. Each contains a preserved `_from-Branch-AI-repo` reference folder, plus project-specific original data/visual assets where present.

The five earlier editorial guides were appended to local README statements, retaining the original local content prefix and original local peer audits. Every guide contains prerequisites, skills/stack, implementation milestones, independent test matrix, caveats and learning resources.

**Provenance caveat:** The five local statement/audit Git blob hashes **do not match** the current authoritative `01-edu/Branch-AI@master/subjects/ai` counterparts. They must be described as preserved existing local versions, not verbatim current upstream originals. Official/source-versus-local hashes are separately stored in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json). See [PROVENANCE.md](./PROVENANCE.md).

## Scope and content gaps

- Official `01-edu/Branch-AI/subjects/ai` currently exposes **22 names**. Eight are now represented locally; **14 additional source-backed directories** remain to be imported and evaluated for curriculum grouping.
- Historical planning total of **27** requires authoritative original Galaxy node metadata; neither the existence of 22 source folders nor the local five proves an exact official Galaxy count.
- Source-linked model training datasets, local supplemental files and image blobs have **not yet been independently audited for complete bytes and safe availability** in this batch.
- Kaggle/hosted competition scoring and external URL reachability remain time-variable and have not yet been verified live.
- Student models, performance scores, CNN inference, financial strategies and peer audit scripts have **not** been executed. Source-guidance reconstruction is not learner-solution grading.

## Mandatory automated acceptance

1. Verify unchanged Git blob hashes of five adapted local statements/audits plus three source-exact official statements/audits.
2. Enforce one and only one editorial boundary, plus six required guide sections for each project.
3. Pin the exact original roster and separate upstream hashes, rejecting silent substitution or source drift.
4. Validate new editorial and track-navigation relative links. Historical source/audit link issues should be recorded as warnings rather than altering originals.
5. Add regression tests and wire them to GitHub Actions, confirming the actual runner result.
6. Inspect remaining datasets/assets and the 14 additional verified upstream subjects in subsequent implementation batches.

## Safety and reproducibility

Use authorized datasets only, avoid real-world credit underwriting or sentiment surveillance, and document model bias and evaluation leakage. Full source integrity does not imply consent, privacy compliance, model accuracy, or safe downstream deployment.

## Implemented source and provenance CI — 2026-11-06

The first [AI-specific curriculum validation run 42216690065](https://github.com/Vict1111-code/learning-platform/actions/runs/42216690065) completed **successfully** on commit `c80ea1235`. Actual GitHub Actions logs confirmed **11 synthetic regressions passed** and **AI track gate: five adapted local statements, audits and archived source copies; 0 errors, 2 historical link warnings**. These two original material warnings were deliberately not addressed by rewriting preserved original text.

- `scripts/validate_ai_branch.py` pins the existing *local pre-enrichment* README Git blob prefixes and unchanged local peer audits, verifies the five preserved `_from-Branch-AI-repo/README.md` copies, exactly one reconstruction guide boundary per parent, all six required guide sections and valid editorial/navigation local links.
- `scripts/test_ai_branch_validators.py` supplies **11** synthetic cases: correct track root and clean fixture; altered local statement, audit or archived reference; missing guide/heading; broken editorial link; false claim of official byte parity; fabricated subject name; permissible guide-only addition.
- Both scripts are integrated into `.github/workflows/validate-curriculum.yml`. Existing original relative links are warnings, whereas new editorial or track-navigation broken links cause CI failures.
- Importantly, **these green checks prove local preservation, not equality to today's official `01-edu/Branch-AI@master`**. Separate upstream and local hashes are pinned in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json), and the version discrepancy is documented in [PROVENANCE.md](./PROVENANCE.md).
- **Pending acceptance:** Source-backed integration and exercise-level audits for the additional **17 named upstream AI directories**, external resource/dataset verification and official Galaxy node-and-edge placement. No training/data pipelines or learner solutions have been executed.

## Foundational AI exercises: exact original import and CI — 2026-11-06

**Implemented:** Imported official `01-edu/Branch-AI@master/subjects/ai` **NumPy, Pandas and Data Wrangling with Pandas** as three additional source-backed subjects, each containing one source-exact original statement prefix, a **verbatim original peer audit**, and a separately marked six-section learning guide. Original README prefixes were directly compared to upstream **3/3 exact**, with original audit Git SHA values pinned separately.

| New subject | Official statement SHA | Official audit SHA | Original exercises |
| --- | --- | --- | --- |
| NumPy | `b73a62308f7ea8580f1d5071818ad186ed8d5e64` | `2c20fb3e6255443ed4c12001ddde50b0974bb725` | 10 (0–9) |
| Pandas | `65fa987a74633a7d8710588fd97e1bde5521123c` | `5b4659dbe55f7f0937e381d4417b9c05410b0e98` | 5 (0–4) |
| Data wrangling with Pandas | `bdfe26a3775727780d6153920337a8468096e7a1` | `266976c5eb48552d3c8e39fbd8cb9f7b32a090de` | 7 (0–6) |

**Original data recovery:** All **six** official data files are restored to their source-relative paths and pinned by blob SHA in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json). NumPy: `model_forecasts.txt` (`fc8bc14c18bc7e00ec536f900e20ad03fbe619d8`), `winequality-red.csv` (`9bb4e3cd10475593334526fd8deb9e809800f061`), `winequality.names` (`4e1de1f26d714b5212811eaea96e4564dc2ca0fb`). Pandas: `iris.csv` (`0a1b2563c703c81f92ce0f78671cc051d798a6f8`), `iris.data` (`6afec080b8c4e1efea97110eeca77a44cb7ecd76`), `Ecommerce_purchases.txt` (`15fa2909bf0e4f0b8760f2dc1b929a564d70f7e4`). The large ecommerce dataset (2,745,852 bytes) was restored using [dedicated SHA-checked GitHub Actions](https://github.com/Vict1111-code/learning-platform/actions/runs/42222884807), whose run **passed**. Its exact Git blob ID was re-read from the destination directory metadata; the five smaller data files also match upstream blobs.

**Automated preservation:** `scripts/validate_ai_branch.py` now enforces an explicit split between **five adapted local-source versions** and **three current official-byte-identical imports**, immutable original statement/audit SHA for all eight, five preserved `_from-Branch-AI-repo` reference copies, exact six-file data roster/hash, one six-heading guide for each project, and editorial/navigation local-link validity. False official provenance for legacy material remains a failure. `scripts/test_ai_branch_validators.py` now has **15** regression tests, including exactness flags, altered/missing datasets and a tampered newly imported audit. [CI run 42223326740](https://github.com/Vict1111-code/learning-platform/actions/runs/42223326740) completed **successfully**, with **15 passing tests**, eight original statement/audit pairs, six checked datasets, **zero errors**, and **two preserved historical NLP source-link warnings** for `bbc_news_train.csv` and `bbc_news_tests.csv`.

**Exercise coverage / caveats:** NumPy's ten exercises cover setup through slicing, broadcasting, NaN, wine and ten-team pairing. Pandas' five cover setup, DataFrame creation, electricity readings, e-commerce purchases and missing Iris values. Data Wrangling's seven cover setup, concat, joins, MultiIndex merges, `groupby.apply`, `groupby.agg` and unstack. Guides explain goals, acceptance checks and dependency constraints; **no student exercises or notebooks have been implemented or executed**. Source Python/pandas/NumPy version references are historical.

**Revised counts:** The official `01-edu/Branch-AI/subjects/ai` listing contains **22 named directories**; **eight** are now present (five legacy adapted plus three exact imports), and **fourteen** remain for future source-specific investigation. The historical planning count **27** still lacks an authenticated Galaxy node-and-edge export. Do not invent five additional subjects or claim official unlock order based on this directory count.

**Next:** Preserve original assets and audits while importing the next source-verified foundations (e.g. `visualizations`, `linear-regression-with-scikit-learn`, other sklearn/ML pipeline exercises), separately handling larger binary visualization GIFs and datasets. Verify original linked household-power CSV and missing NLP BBC files with reliable provenance, and audit external URL relevance. Continue updating `curriculum/AGENT.md` after every implementation batch.

