# Full Stack Side Branch — Original source and audit validation

**Updated:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Four source-confirmed original project/audit pairs and four individualized guides complete. Strict source/guide CI **passed**. Starter archives, missing original Stock Exchange Sim examples and Galaxy ordering remain pending.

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
