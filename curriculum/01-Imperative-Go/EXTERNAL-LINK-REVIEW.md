# Imperative Go — External learning-resource audit

**Date:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Inventory complete for the 23 **editorial** project learning guides; **live verification incomplete**. Historical source instructions are intentionally excluded from edits and from the learner-guide URL count.

## Reproducible inventory

`python3 scripts/audit_imperative_links.py`

The inventory command identifies Markdown HTTP(S) links in the editorial portion of each of the 23 project READMEs, groups repeated URLs and prints every path that uses them. The initial successful [GitHub Actions run 41964565829](https://github.com/Vict1111-code/learning-platform/actions/runs/41964565829) reported **60 distinct learner-facing links across 23 subjects**. The inventory runs in CI, but does **not** request external webpages or certify their current status. Subsequent editorial link replacements may change the unique URL count.

### Manually tested references (sample, not exhaustive)

| Resource | Observed result on 2026-11-05 | Disposition |
| --- | --- | --- |
| [Go `net/http` package](https://pkg.go.dev/net/http) | Official documentation retrieved | Retain |
| [Go — Add a test](https://go.dev/doc/tutorial/add-a-test) | Official Go tutorial retrieved | Retain |
| [Docker build best practices](https://docs.docker.com/build/building/best-practices/) | Official documentation retrieved | Retain |
| [Docker labels](https://docs.docker.com/engine/manage-resources/labels/) | Official documentation retrieved | Retain |
| [GitHub OAuth authorization](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps) | Official documentation retrieved | Retain |
| [MDN web forms](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms) | MDN documentation retrieved | Retain |
| [Nominatim Search API](https://nominatim.org/release-docs/latest/api/Search/) | Official Nominatim documentation retrieved | Added as correct forward-geocoding reference |
| [Nominatim public server usage policy](https://operations.osmfoundation.org/policies/nominatim/) | Official policy retrieved | Retain; its public endpoint has explicit rate/identification/attribution limits |
| `https://github.com/01-edu/groupietrackers-api` | GitHub URL returned 404 in direct retrieval and repository API check | Removed from **editorial** claim of an accessible source; replaced with a link to the verified original [Groupie Tracker subject](https://github.com/01-edu/public/blob/master/subjects/groupie-tracker/README.md) |
| `https://groupietrackers.herokuapp.com/api` and `.../api/artists` | Not accessible through verification browser | **Unresolved**: original contract preserved; no verified live mirror or authenticated historic dataset |

### Corrections to editorial teaching material

- `groupie-tracker/README.md` no longer claims the unavailable `01-edu/groupietrackers-api` repository is an accessible source for local reproduction. Its historical source specification remains verbatim, and no substitute dataset or API is invented.
- `groupie-tracker/geolocalization/README.md` replaces a misleading browser-device Geolocation API resource with official **forward geocoding** documentation. It explicitly distinguishes device geolocation from geocoding of historical concert addresses and identifies Nominatim public-service constraints. Neither the original task nor audit was rewritten.

## Still required to close the external-link quality gate

1. Verify the other URLs printed by the inventory command and record redirects, dead pages, replacements and access limitations separately. **Most of the ~60 editorial URLs have not been individually opened**.
2. Inventory/check original source URLs **separately** from editorial resources. Keep historical links intact, and provide modern substitutes only where independently verified.
3. Resolve the Groupie Tracker API and its expected historical audit dataset, ideally through a verifiable original archive or officially documented setup. A different artists API is not automatically equivalent.
4. Check external non-MD URL patterns, including code-span URLs and URLs embedded in source instructions; the current inventory intentionally counts Markdown URL targets in editorial sections only.
5. Re-run both structural and source-integrity CI after all edits, preserving the original 23 instruction-prefix hashes and 23 canonical peer audits.
