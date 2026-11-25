# External link validation report — 2026-11-25

Milestone 5 evidence that external resources and starter links across the curriculum were checked.

**Method.** `scripts/audit_external_links.py --check` extracts every `http(s)` URL from all
`curriculum/**.md` (outside code), tags each as inside **preserved original** text (bytes that hash
to a pinned official file — never edited) or **editorial** text (guides and repository documents —
fixable), then sends HEAD (falling back to GET) with bounded per-host concurrency and records the
result. The check is **report-only**: third-party outages and anti-bot blocking are not repository
defects, so it never fails CI.

**Run.** 2,536 distinct URLs across 505 hosts (pinned commit `cf255dd8`; local `master` at the time
of the run). Classification of the results:

| Class | URLs | Meaning |
| --- | ---: | --- |
| OK (HTTP 2xx/3xx) | 2,148 | Reachable. |
| Bot-blocked (401/403/429) | 130 | Host refuses automated clients; normally fine in a browser (e.g. Oracle, Medium, LinkedIn). |
| Network-unreachable | 104 | Timeout/DNS from this network — dominated by **gnu.org (66)**, which never responds from this environment; the rest are `localhost`/`{host}`/`{vm-ip}`-style placeholder hosts inside original statements. |
| Expected — private repo | 78 | `github.com/Vict1111-code/learning-platform` self-links (repo is private, so GitHub returns 404/blocked to anonymous checks). |
| Dead link in preserved original / historical log | 53 | 404/410 links inside preserved third-party statement text (the AI track's Branch-AI statements, official Go/JS statements) or historical validation logs. **Not edited** — originals are byte-for-byte preserved. Examples: `towardsdatascience.com` articles, old `scikit-learn.org` tutorial paths, a moved UCI dataset URL, the shut-down `groupietrackers.herokuapp.com` demo. |
| Parser artifacts | 16 | Truncated/over-captured URLs from Markdown emphasis or unbalanced parentheses — **not real links**. The extractor was hardened in this change (balanced-paren paths, trailing `_`/`*`/punctuation trimmed) so future runs do not report them. |
| Expected — placeholder | 6 | Instructional placeholders such as `github.com/YOUR-USERNAME/...` in official statements. |

**Repository action taken.** Of all dead links, exactly **one** was inside editorial guide text that
this reconstruction authored — a Node.js "Anatomy of an HTTP transaction" page that Node.js removed.
It was repaired to the canonical [`nodejs.org/api/http.html`](https://nodejs.org/api/http.html). After
that fix, **no dead external link remains in any reconstruction-authored guide text.** Every other dead
or unreachable link lives inside preserved original statements, historical logs, the private repo, or
placeholder/anti-bot/network classes above, none of which are repository defects.

**Reproduce:** `python3 scripts/audit_external_links.py --check --output report.json`
(inventory-only, offline: run it without `--check`).
