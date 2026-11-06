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
