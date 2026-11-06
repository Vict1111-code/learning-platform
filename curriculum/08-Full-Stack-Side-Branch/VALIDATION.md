# Full Stack Side Branch — Original source and audit validation

**Updated:** 2026-11-06  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Four source-backed original projects/audits and four editorial guides source-verified; **all 13 original Stock Exchange Sim example files restored and hash-protected; all three starter ZIPs CRC-validated**; 30/30 external public URLs reachable. Official Galaxy count and unlock order remain unverified.

## Source verification

| Subject | Original README Git SHA | Original audit Git SHA |
| --- | --- | --- |
| Mister Quiz | `e092432d66115e6e1acfaf81c74d475e04390f09` | `3a79334911cb1dc243982fa123725e68055160ea` |
| Netfix | `8e5272fd1d54c2e07bc25be0fe248893fdd4616d` | `8bac9d2d919c83ad734081b025869a648f2b14b3` |
| Shop | `52889ebde969f393f7a0fca510ed189a0f8c4036` | `a476ae99b9bd78b8021cf9f72a82109c7410155c` |
| Stock Exchange Sim | `ca9ef2f864b58f467bf5b6bef442781ac9f5bec3` | `c9c503a28a50028e3812ea7fe1e0d8c4afd8c990` |

The current four local original README and four peer-audit Git SHA values **match official `01-edu/public@master` exactly (8/8)**. After learning-guide additions, the source prefix of each reconstructed README was directly fetched and compared against official upstream **4/4 exact matches**, one editorial separator and six required guide sections per subject. [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json) pins all eight hashes.

## Audit-contract findings

**Mister Quiz:** PHP/Laravel starter; login/registration, complete-question gating, persistence of quiz questions across refresh/navigation, five mandatory categories, profile-only own user, category correct/total, XP and rank and top-ten leaderboard. The source rank ranges overlap at exactly 5000 XP.

**Netfix:** Python/Django **3.1.14**; missing Customer model must be initialized, distinct Company/Customer fields and registration constraints, Company service creation scoped by field, `All in One` cross-field exception, Customer-only request history and price × hours cost. Ratings/pagination bonus.

**Shop:** Ruby **3.0.0**, Rails **6.1.3**; Devise registration permitted parameters, sellers can only edit/delete own ads, Cart model and current_cart concern, item count/total, removal, temporary notifications, confirmed Empty Cart, independent signed-in cart and anonymous cart merge. Payments bonus.

**Stock Exchange Sim:** A **compiled language of choice**, original configuration grammar, concurrent process/resource scheduling and logged starts, independent checker, two original configs (finite and self-sustaining), waiting-time bound, finite and cyclic sample audit, and invalid-resource checks. The original README and audit link many `examples/**` files **absent** from both current local subject directory and upstream subject directory metadata. These tests cannot be certified runnable until authentic missing fixtures are recovered; preserving the original text is required.

## Outstanding acceptance

1. Enforce README/audit Git SHA, exactly-one-guide and six-section headings in CI; local editorial link errors must be hard failures and legacy original links must remain warnings.
2. Check live external resources and inspect original framework starter ZIPs and Mister Quiz SQL seed **without executing** untrusted code.
3. Locate authentic Stock Exchange Sim example fixtures and verify audit/exercise semantics without inventing missing example content.
4. Reconcile the historical count **nine** and editorial quest order with original named Galaxy nodes and edges. No newly invented exercise folders or learner solutions are implied.

## Source-integrity CI and first-batch sign-off — 2026-11-05

- `scripts/validate_full_stack_side.py` enforces the **exact four-name roster**, original Git blob SHA of four README prefixes and four canonical audits, exactly one marked reconstruction guide containing all six mandatory sections, and valid newly authored editorial/navigation links. Broken relative links in historical source/audit material remain **warnings**, never altered official text.
- `scripts/test_full_stack_side_validators.py` contains **ten** synthetic regression scenarios, including a configured track-root assertion, original README/audit modification failures, missing/invalid guide failures, broken editorial links, wrong roster and permissible editorial-only changes.
- The first CI attempt with tests, [run 41986614077](https://github.com/Vict1111-code/learning-platform/actions/runs/41986614077), **failed** due to a copied synthetic index link to `math-skills` (outside this branch), not to any changed official source. Corrected the fixture to `mister-quiz` (commit `dae3075`).
- The subsequent [GitHub Actions run 41986712826](https://github.com/Vict1111-code/learning-platform/actions/runs/41986712826) on `dae3075ddf8e08b92e5bfee72d517c3a11c31995` **completed successfully**, including the Full Stack Side Branch regression and integrity validation steps.
- **Original missing assets:** The current `stock-exchange-sim` directory and upstream `01-edu/public/subjects/stock-exchange-sim` directory list only the canonical statement and audit. They do not include the `examples/simple`, `examples/build`, `examples/seller`, `examples/fertilizer`, `examples/errors`, and `examples/checkererror` files referenced within the preserved original documents. Do not claim these original sample-based audit tests have been run.
- The three source-provided framework starter archives (`mister_quiz.zip`, `netfix.zip`, `shop.zip`) and Mister Quiz's `questions_and_answers.sql` have not yet been downloaded or content-verified. Online learning references and framework compatibility with modern runtimes remain to be examined in a separate acceptance batch.
- The historical proposed branch count **nine** has not been reconciled against an original named Galaxy export; **four independent subject-and-audit pairs** are verified in this folder. Their relative order in `QUESTS.md` is editorial, not authoritative Galaxy unlock metadata.

## Live external resource, starter ZIP and SQL audit — 2026-11-06

**Verified run:** [Full Stack Side Branch live audit 42211583243](https://github.com/Vict1111-code/learning-platform/actions/runs/42211583243) and [curriculum validation 42211583496](https://github.com/Vict1111-code/learning-platform/actions/runs/42211583496) both completed **successfully** on commit `449694b6`. The inventory totals **31 distinct URLs** across the four canonical original statements/audits and appended guides. **30/30 public URLs were reachable**, with no public HTTP or network failures; **one** `http://localhost/phpmyadmin/` URL was intentionally classified `local_development_only` and never probed remotely. A local development address is not a broken public learning resource.

### Source-supplied assets

| Asset | Actual runner result | Fingerprint / scope |
| --- | --- | --- |
| [Mister Quiz ZIP](https://assets.01-edu.org/mister-quiz/mister_quiz.zip) | **12,240,429 bytes**, valid ZIP, **8,172 entries**, CRC passed; no unsafe paths/symlinks flagged | SHA-256 `7d97339008e620e329d0ba3a6fb49f950097279f33625aff329797fe22f68489` |
| [Netfix ZIP](https://assets.01-edu.org/netfix/netfix.zip) | **66,244 bytes**, valid ZIP, **89 entries**, CRC passed; no unsafe paths/symlinks flagged | SHA-256 `34a45bf3eec9bc03ad320bff5f483426bb244a6adc45662077ae3f293fbf9e23` |
| [Shop ZIP](https://assets.01-edu.org/shop/shop.zip) | HTTP reachable, declared **117,981,060 bytes**; intentionally **not downloaded** because it exceeds the 40 MiB cap | **No SHA-256 or ZIP-content certification** |
| [Mister Quiz SQL seed](https://assets.01-edu.org/mister-quiz/questions_and_answers.sql) | **10,425 bytes**, UTF-8 valid, 303 lines, SQL `INSERT INTO` present, no `CREATE TABLE` detected | SHA-256 `c2fdb40f66d6b43bae07674edeb4776041b4cb9db7364bacd50066347c812440` |

Full dated fingerprint manifest: [ASSET-VERIFICATION.json](./ASSET-VERIFICATION.json). These are **observed byte fingerprints**, not upstream signed releases or proof of runtime compatibility/security. Nothing in the ZIPs was extracted, compiled, run or imported into a database. SQL is inspected only as text; the original application's migrations/schema still need to be applied for a real learner implementation.

### Audit tooling and corrected regressions

- `scripts/audit_full_stack_side_resources.py` creates a per-URL provenance inventory, performs bounded live HTTP checks, safely inspects the two smaller starter ZIPs using ZIP CRC and path checks, refuses oversized downloads and inspects the quiz SQL as inert UTF-8 text. It does not execute source files or SQL.
- `scripts/test_full_stack_side_resources.py` contains **nine** synthetic tests, including URL deduplication, correct track path, inert ZIP checks, traversal detection, HTTP 416 retry, SQL marker recognition and **no remote HTTP probe of localhost**.
- The first runs of the new checks failed because the SQL keyword regex used incorrect escape sequences, so `INSERT INTO` was not recognized. Corrected in commit `34dd755`. Next, the HTTP audit reported a dead **editorial** scheduling Wikipedia URL, replaced with a university scheduling reference (commit `bc3c351`). The original `localhost/phpmyadmin` development URL is now correctly tagged `local_development_only` without a network request (commits `a970347`, `449694b`). **No original statement or audit text was modified.**
- Network-enabled workflow `.github/workflows/audit-full-stack-side-resources.yml` retains the detailed `full-stack-side-resource-audit.json` artifact for 30 days, while offline resource tests/inventory are part of `.github/workflows/validate-curriculum.yml`.
- The original source/guide validator has been extended to require [MISSING-EXAMPLES.md](./MISSING-EXAMPLES.md) alongside the track documents, with matching fixture updates. That document enumerates authentic Stock Exchange Sim example paths referenced in the original audit but **not present** in inspected original/local subject directory listings, and establishes a provenance-first restoration procedure. **No synthetic fixture substitutes were created.**

### Remaining acceptance

1. **Shop:** Evaluate its ~118 MB original archive in a separately controlled, larger-resource environment if needed, with explicit storage/memory caps and no execution; currently URL is reachable but ZIP integrity and contents **unverified**.
2. **Stock Exchange Sim:** Recover authentic `examples/**` assets from official or otherwise authoritative source evidence, then extend source manifests. Do not certify missing-file original audit cases as runnable.
3. **Galaxy:** Confirm the historical proposed nine-subject count against named official node/edge metadata. Four subject-and-audit pairs are currently source-confirmed; existing quest order is editorial.
4. Application implementation tests, framework security upgrades, model correctness and assessor pass/fail are **outside documentation reconstruction**. Original upstream bytes must continue to be preserved exactly.


## Original Stock Exchange Sim fixtures recovered; Shop ZIP CRC passed — 2026-11-06

**Critical correction to the earlier entries on this page:** The statement that the original upstream `stock-exchange-sim` subject had only `README.md` and `audit/`, or that its `examples/` directory did not exist, was **incorrect**. The official [`01-edu/public@master` directory](https://github.com/01-edu/public/tree/master/subjects/stock-exchange-sim/examples) has **six subdirectories and thirteen original configuration/log files**. The older missing-fixture claims in the dated historical sections above are superseded by this verified finding.

The thirteen files were restored to the reconstructed `stock-exchange-sim/examples/` path, including the **2,164,755-byte `fertilizer/fertilizer.log`** downloaded using a restricted GitHub Actions workflow that verified both its file length and exact upstream Git blob SHA before committing. All **13/13** recovered file Git blob IDs have now been verified against the original GitHub directory metadata; hashes and expected path roster are pinned in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json). [MISSING-EXAMPLES.md](./MISSING-EXAMPLES.md) now documents the **resolved historical gap**, despite retaining its old filename for stable links.

- The original parent `README.md` prefixes and canonical audit texts were **not edited**. Only the appended Stock Exchange Sim learning guide was updated to reference restored authentic files.
- `scripts/validate_full_stack_side.py` now requires exactly the original **13 fixture paths** and verifies their blob SHAs, alongside the prior four original statements, four audits and six editorial guide sections per project.
- `scripts/test_full_stack_side_validators.py` now includes **three additional negative fixture regressions** (tampering, deleted `fertilizer.log`, substituted same-count fixture). The synthetic clean fixture was updated to supply correct fixture data. [Curriculum run 42213543088](https://github.com/Vict1111-code/learning-platform/actions/runs/42213543088) passed the fixture integrity regression suite and actual branch validator.
- Restoring official tests **does not** imply that learner-written Stock Exchange Sim scheduler or checker executables were run or passed.

**Large Shop starter ZIP:** The official [`shop.zip`](https://assets.01-edu.org/shop/shop.zip) was downloaded as inert data on the GitHub-hosted runner with an isolated temporary disk file, **135 MiB maximum compressed size**, **900 MiB expanded-size limit** and **50,000-entry cap**, with no extraction or execution. [Inspection run 42213769953](https://github.com/Vict1111-code/learning-platform/actions/runs/42213769953) passed all five ZIP-safety tests and produced:

| Property | Verified result |
| --- | --- |
| Download size | **117,981,060 bytes** |
| SHA-256 | `f538f6581a8922cf0c90523ca8b162edb6ad19c31c238c6b2f2d3b6b1e2e653b` |
| ZIP directory and CRC | **Valid; complete CRC test passed** |
| Archive entries | **38,168** |
| Uncompressed bytes | **284,317,310** |
| Unsafe paths, symlinks or encrypted entries | **None flagged** |
| Rails application indicators | `Gemfile`, `config/routes.rb`, `products_helper.rb`, registrations controller — **present** |

The earlier first Shop run skipped CRC due to a deliberate 30,000-entry cap; after safely increasing the cap to 50,000, ZIP CRC validation succeeded. The original framework archives for **Mister Quiz, Netfix and Shop have now all been downloaded, hashed and CRC checked**; their observed fingerprints are recorded in [ASSET-VERIFICATION.json](./ASSET-VERIFICATION.json). No app, binary, gem, dependency or SQL file was executed.

### Updated acceptance status and remaining boundary

- **Original text and fixture provenance:** Four official README/audit pairs and **13** official Stock Exchange Sim fixtures have source-hash integrity checks.
- **External asset checks:** **30/30 public URLs reachable**, one intentionally excluded localhost development URL; three framework ZIPs pass static ZIP integrity checks; Mister Quiz SQL seed has a recorded SHA and UTF-8/SQL-marker validation.
- **Runnable learner outcomes:** No actual learner projects have been built or tested. Source/asset verification cannot establish project functionality, security or successful grading.
- **Remaining authoritative curriculum decision:** Verify official Galaxy node identities and unlock edges. The historical planning count **nine** is unproven versus the **four** verified main subjects; thirteen nested Stock Exchange Sim input/log fixtures must **not** be counted as independent exercises.
