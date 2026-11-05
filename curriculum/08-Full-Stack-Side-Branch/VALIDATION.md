# Full Stack Side Branch — Original source and audit validation

**Updated:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Four source-confirmed original project/audit pairs; four individualized learning guides completed. Automation, external starter archive and official Galaxy checks remain to be verified.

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
