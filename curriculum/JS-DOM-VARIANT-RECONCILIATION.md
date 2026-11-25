# Official JavaScript DOM alternate-source reconciliation (2026-11-06)

**Pinned upstream:** [`01-edu/public@cf255dd85e85da3dfd55aee4873c89b25c14b04c`](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects)  
**Reconstructed branch:** `feat/piscine-progressive-quests`  
**Scope:** Review of independently named `-dom` subject roots not captured by the exact-name snapshot. Source-name differences **must not** be silently equated to missing Galaxy nodes or duplicate exercises.

## Verified distinct original variants

| First-party base subject | Original README blob | Independently published `-dom` variant | Variant README Git blob | Preliminary finding |
| --- | --- | --- | --- | --- |
| `get-them-all` | `8e145eb9971df8413edbf1f1f82e31cea4c41164` | `get-them-all-dom` | `2644c5bf5e45056a44c621cc14e3072252c70b7c` | Strong source-text overlap; still not byte-identical; check variant's bundled fixture set before alias decision |
| `gossip-grid` | `648981cfa66f8ce65e6325dd66eec7565c680a14` | `gossip-grid-dom` | `f7acd449683580b937f935882e3f5bb5f47dc808` | Distinct wording/requirements, including form and range-slider directions; not safe to classify as a pure alias |
| `fifty-shades-of-cold` | `c54cffd217c8be0d40490c480f643b0869eaa732` | `fifty-shades-of-cold-dom` | `9ad8d2e840fd8c96869cbe906de039c63aa6c3ec` | Related color-class DOM functions but independently versioned wording, inputs and markup |
| `build-brick-and-break` | `8712a43d732610fab1f48208ea15043fd1256b57` | `build-brick-and-break-dom` | `d90b848421c334e4b07bb5058ee8cafcaead0022` | Related three-column brick task, distinct text; not byte-identical |

The reconstructed Quest 06 versions of these **unsuffixed** slugs begin with the corresponding first-party unsuffixed original statements. This does not establish that either version is an official Galaxy unlock node. These four `-dom` directories remain **variant-needs-semantic-review**, not confirmed missing project assignments and not verified aliases. Their original public directories have the following support-file requirements:

- `get-them-all-dom`: `README.md`, `get-them-all.data.js`, `get-them-all.html`.
- `gossip-grid-dom`: `README.md`, `gossip-grid.data.js`, `gossip-grid.html`.
- `fifty-shades-of-cold-dom`: `README.md`, `fifty-shades-of-cold.data.js`, `fifty-shades-of-cold.html`.
- `build-brick-and-break-dom`: `README.md`, `build-brick-and-break.html`.

Do not create a README-only recovered variant where its original source directory contains these support files. Next audit should compare function signatures, required file names, link targets and original fixtures to identify genuinely separate learner assignments versus historical variants.

## Two complete text-only DOM subjects recovered

- [`first-words-dom`](./00-Piscines/piscine-js/quest-06-browser-dom-and-interaction/first-words-dom/README.md), Git blob `302341a6b953a53a14f189495fac16be3efd5913`.
- [`action-reaction-dom`](./00-Piscines/piscine-js/quest-06-browser-dom-and-interaction/action-reaction-dom/README.md), Git blob `1dffd1e1e0b529fdba45da8ef2a6eddbd09ac52a`.

Each pinned source directory contains only its original README. These two first-party named subjects were recovered under JS Piscine Quest 06 with the original statement kept byte-identical before separately marked editorial guidance. They are distinct official source subjects; their exact Galaxy placement and prerequisite unlock status are **not independently established**.

**Validation:** `curriculum/00-Piscines/piscine-js/RECOVERED-JS-DOM-SOURCES-2026-11-06.json` pins the two original README hashes; `scripts/validate_recovered_js_dom.py` checks source byte prefixes, guide headings and both navigation lists. This script is wired into the curriculum workflow. JavaScript Quest 06 now has **14** indexed exercises; all eight Piscines have **435** exercise folders (previously 433). The old refreshed-tree baseline had 429 unmatched official-name candidates before three other JS recoveries; after those three plus these two, **424 candidate names** remain as an arithmetic residual, not a freshly recomputed full-tree snapshot nor a proven 424 omitted projects.

## Resolution — complete alternate original versions preserved (2026-11-06)

**Status upgraded from source-unresolved to `alternate-source-preserved`; Galaxy equivalence still unverified.** All four official `-dom` source directories were recovered completely as byte-preserving original statement prefixes with their authentic public HTML/JS companion fixtures and separately marked editorial learner guides. This preserves historical first-party source variants without doubling the required learner quest sequence.

**Canonical location:** [`00-Piscines/piscine-js/source-variants/`](./00-Piscines/piscine-js/source-variants/README.md) — deliberately outside the numbered `quest-*` directories. The initial staging location inside Quest 06 was rejected by the strict exercise-coverage validator as an unlisted exercise folder, so the exact same Git tree was relocated intact to this optional source appendix. Quest 06 and top-level JavaScript Piscine QUESTS link to the optional appendix. Four source variant README originals plus seven original HTML/JS assets are recorded in [the Git-SHA manifest](./00-Piscines/piscine-js/source-variants/SOURCE-MANIFEST.json) and validated by `scripts/validate_js_dom_alternates.py`.

The first-party text comparison indicates `get-them-all-dom` differs primarily by omission of a CSS-file instruction; `gossip-grid-dom`, `fifty-shades-of-cold-dom` and `build-brick-and-break-dom` share the overall required function themes with their unsuffixed originals but rewrite multiple procedural statements. The **separate published directories and original assets** warrant preserving both versions; they do not establish that learners must complete both nor prove distinct Galaxy nodes. Original private audits are not available. No combined synthetic statement was created.

[CI run 42259709416](https://github.com/Vict1111-code/learning-platform/actions/runs/42259709416) **passed** after relocation and link/validator repair. The failure of preceding intermediate runs reflected the temporary extra nested quest folder and temporarily stale optional-appendix links. Source Git hashes were unchanged throughout the relocation.

Catalog arithmetic: the refreshed pre-JS baseline had 429 exact-name unmatched candidates; five unique JS exercise recoveries brought that to 424, and preservation of four original `-dom` directory slugs reduces the **name-only** residual to **420**. Do **not** count those four preserved alternative versions as four more *required* exercises. The eight-Piscine mandatory exercise count remains **435** pending further distinct additions.
