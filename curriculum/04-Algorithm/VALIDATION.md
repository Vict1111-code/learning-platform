# Algorithm — Source and audit validation log

**Updated:** 2026-11-05  
**Working branch:** `feat/piscine-progressive-quests`  
**Stage:** Four subject guides enriched, original source comparisons verified; CI and live-resource confirmation pending.

## Verified original inventory

The current `04-Algorithm` directory contains exactly **four** named subject folders, each with an original statement README and a canonical `audit/README.md`: `math-skills`, `linear-stats`, `guess-it-1`, `guess-it-2`.

The earlier planning count **nine** cannot be treated as five missing projects without named authoritative evidence.

| Subject | Official README SHA | Official audit SHA |
| --- | --- | --- |
| Math Skills | `94a4ab1308c662ef580ed60b4dbb0d8ed296bf34` | `a1341ba56fd6481c52a82dd5bc99cd7ff8ad69d3` |
| Linear Stats | `31082a678d95849f7c32527ca3f91e56e65ecb7c` | `3d9e6c2210a7ed1a01baf4917159180754b621c4` |
| Guess It 1 | `c56a7964a9ca679f65df082ddf901f7d4b747c1d` | `ac69272e81614058d99195b7773d2269e3856661` |
| Guess It 2 | `a58b2d2d31c57ed6b973524ad1831968a7779384` | `8d274c1e185ccffb89277a3b7a88b66784ba790c` |

Read all eight local source/audit Git blob SHAs and their official `01-edu/public@master` equivalents: **8/8 exact hash matches**. After editorial enrichment, re-read all four README prefixes and compared with official original content: **4/4 exact matches**, each with exactly one guide boundary and all six required teaching sections.

## Semantic and peer-audit findings

- **Math Skills:** four labeled rounded integer outputs; source identifies a *statistical population*. Audit compares program outputs with a reference executable on initial + three fresh datasets.
- **Linear Stats:** zero-based line index `x`, six decimals for slope and intercept and ten for Pearson coefficient; audit compares four generated datasets with the reference program.
- **Guess It 1:** executable `student/script.sh` in tester root, Go/JS/Rust/Python, next-value intervals, Data 1–3 and three-run competitions against big-range, average and median, with 2/3 wins as required. `nic` is bonus.
- **Guess It 2:** same packaging, Data 4–5, comparisons against big-range, linear-regr and correlation-coef; `mse` and `nic` are bonus. Original `linear_stats` wording refers to the `linear-stats` subject folder.
- **Tester archives:** original requirements reference `https://assets.01-edu.org/guess-it/guess-it-dockerized.zip` and `https://assets.01-edu.org/stats-projects/stat-bin-dockerized.zip`. Binary content, format and current availability need external verification. Do not replace them or claim the local repo contains test datasets.

## Quality gates and open acceptance

The pinned manifest at [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) enables exact Git blob verification. [QUESTS.md](./QUESTS.md) and [PREREQUISITES.md](./PREREQUISITES.md) describe recommended quests and source-explicit dependencies.

Outstanding: automate the source/structure checks, run GitHub Actions, perform live external URL and binary tester validation, inspect Galaxy node data and compare all exercise/audit semantics for edge cases. Source-preserving documentation does **not** constitute completed learner solutions.


## Initial automated validation — 2026-11-05

- Added `scripts/validate_algorithm.py` to enforce exact four-project roster, original README/audit Git blob SHA preservation, exactly one Reconstruction learning guide per subject, all six required headings, new editorial local-link integrity and existence of index, quests, prerequisite matrix and validation log. Historical original/audit relative links remain warnings rather than rewriting upstream source.
- Added `scripts/test_algorithm_validators.py` with **nine** isolated fixture tests covering pristine subjects, original statement and audit tampering, missing/malformed guides, editorial broken links, historical links, incorrect subject roster and permissible guide edits. Both tools are wired into `.github/workflows/validate-curriculum.yml`.
- First runner with the Algorithm source validator at [run 41977048945](https://github.com/Vict1111-code/learning-platform/actions/runs/41977048945) completed **successfully**; earlier [run 41977030257](https://github.com/Vict1111-code/learning-platform/actions/runs/41977030257) also passed at the script commit. The run carrying the regression-suite invocation is [41977116468](https://github.com/Vict1111-code/learning-platform/actions/runs/41977116468); **its conclusion needs checking**.
- Binary tester ZIPs are not text documents; text-based browser opening is not a full asset download or integrity check. The stats tester endpoint responded with an unsupported `application/zip` content type in a text-fetch attempt, consistent with binary delivery but not proof of zip validity or safety. Guess It tester status is still unverified. Do not claim either binary archive has been downloaded or executed.
- Current scope remains **4/4 source-backed exercises enriched and verified**, while official Galaxy confirmation of the historical nine-planning count, hands-on tester execution and full external resource audit remain open.

