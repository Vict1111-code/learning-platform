# AI Branch — Source preservation and reconstruction validation

**Date:** 2026-11-06  
**Branch:** `feat/piscine-progressive-quests`

## Verified original local inventory

Five existing source/audit pairs: `credit-scoring`, `emotions-detector`, `kaggle-titanic`, `nlp-scraper`, `sp500-strategies`. Each contains a preserved `_from-Branch-AI-repo` reference folder, plus project-specific original data/visual assets where present.

Five new editorial guides were appended to local README statements, retaining the original local content prefix and original local peer audits. Every guide contains prerequisites, skills/stack, implementation milestones, independent test matrix, caveats and learning resources.

**Provenance caveat:** The five local statement/audit Git blob hashes **do not match** the current authoritative `01-edu/Branch-AI@master/subjects/ai` counterparts. They must be described as preserved existing local versions, not verbatim current upstream originals. Official/source-versus-local hashes are separately stored in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json). See [PROVENANCE.md](./PROVENANCE.md).

## Scope and content gaps

- Official `01-edu/Branch-AI/subjects/ai` currently exposes **22 names**. Only five exist as reconstructed parent projects; **17 additional source-backed directories** were found and have not yet been imported, enriched or evaluated for curriculum grouping.
- Historical planning total of **27** requires authoritative original Galaxy node metadata; neither the existence of 22 source folders nor the local five proves an exact official Galaxy count.
- Source-linked model training datasets, local supplemental files and image blobs have **not yet been independently audited for complete bytes and safe availability** in this batch.
- Kaggle/hosted competition scoring and external URL reachability remain time-variable and have not yet been verified live.
- Student models, performance scores, CNN inference, financial strategies and peer audit scripts have **not** been executed. Source-guidance reconstruction is not learner-solution grading.

## Mandatory automated acceptance

1. Verify unchanged Git blob hashes of five *local pre-enrichment* original statement prefixes and unchanged local audits.
2. Enforce one and only one editorial boundary, plus six required guide sections for each project.
3. Pin the exact original roster and separate upstream hashes, rejecting silent substitution or source drift.
4. Validate new editorial and track-navigation relative links. Historical source/audit link issues should be recorded as warnings rather than altering originals.
5. Add regression tests and wire them to GitHub Actions, confirming the actual runner result.
6. Inspect original dataset/assets and the 17 additional verified upstream subjects in subsequent implementation batches.

## Safety and reproducibility

Use authorized datasets only, avoid real-world credit underwriting or sentiment surveillance, and document model bias and evaluation leakage. Full source integrity does not imply consent, privacy compliance, model accuracy, or safe downstream deployment.

## Implemented source and provenance CI — 2026-11-06

The first [AI-specific curriculum validation run 42216690065](https://github.com/Vict1111-code/learning-platform/actions/runs/42216690065) completed **successfully** on commit `c80ea1235`. Actual GitHub Actions logs confirmed **11 synthetic regressions passed** and **AI track gate: five adapted local statements, audits and archived source copies; 0 errors, 2 historical link warnings**. These two original material warnings were deliberately not addressed by rewriting preserved original text.

- `scripts/validate_ai_branch.py` pins the existing *local pre-enrichment* README Git blob prefixes and unchanged local peer audits, verifies the five preserved `_from-Branch-AI-repo/README.md` copies, exactly one reconstruction guide boundary per parent, all six required guide sections and valid editorial/navigation local links.
- `scripts/test_ai_branch_validators.py` supplies **11** synthetic cases: correct track root and clean fixture; altered local statement, audit or archived reference; missing guide/heading; broken editorial link; false claim of official byte parity; fabricated subject name; permissible guide-only addition.
- Both scripts are integrated into `.github/workflows/validate-curriculum.yml`. Existing original relative links are warnings, whereas new editorial or track-navigation broken links cause CI failures.
- Importantly, **these green checks prove local preservation, not equality to today's official `01-edu/Branch-AI@master`**. Separate upstream and local hashes are pinned in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json), and the version discrepancy is documented in [PROVENANCE.md](./PROVENANCE.md).
- **Pending acceptance:** Source-backed integration and exercise-level audits for the additional **17 named upstream AI directories**, external resource/dataset verification and official Galaxy node-and-edge placement. No training/data pipelines or learner solutions have been executed.
