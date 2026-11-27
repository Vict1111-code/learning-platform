# Platform — interactive Galaxy

First module of the platform (PDF milestone 7). It renders the curriculum as the Galaxy:
an interactive radial map where every node links to the real statement in this repository.

**Static by design.** No server of our own, no secrets, no build toolchain. A Python script
turns the curriculum into JSON; plain HTML pages render it. The one backend is optional account
sync on Supabase (see [Accounts and sync](#accounts-and-sync)); every page works without it.

## Run it

```sh
python3 platform/build_index.py     # rebuild the index from curriculum/
python3 -m http.server 8777         # from the repository root
# open http://127.0.0.1:8777/platform/
```

Serve the **repository root**, not the `platform` folder. Every page links to statements under
`curriculum/`, and those links only resolve when that folder is served too. `fetch()` does not
work from `file://`, so it must be served over http.

## Files

| File | Role |
| --- | --- |
| `build_index.py` | Walks `curriculum/` and emits both JSON files below. The only generator. |
| `data/galaxy-topology.json` | Branch layout and node names **transcribed by eye** from the Galaxy reference image, with provenance and limits recorded. Hand-edited. |
| `data/curriculum-index.json` | Generated. Piscines, quests, exercises, tracks, projects, guide/audit flags. |
| `data/galaxy-view.json` | Generated. Compact model the page fetches. |
| `index.html` | The Galaxy view. No framework, no runtime dependency. |
| `dashboard.html` | Progress against the recommended path. Ticks persist in the browser only. |
| `data/learning-path.json` | The owner's recommended progression, hand-edited, checked in CI. |
| `competencies.html` | Competency engine: the overview's 14 graduate competencies, levelled from dashboard ticks. |
| `data/competencies.json` | Hand-edited. Competency names quoted from the overview, plus the editorial mapping rules and level thresholds. |
| `data/competency-map.json` | Generated. Which items build which competency, with the rule that matched each. |
| `portfolio.html` | Portfolio generator: completed track projects as a printable page or Markdown. |
| `js/progress.js` | Shared module: reads dashboard ticks and computes competency levels for the pages that show them. |
| `audits.html` | Peer audits: each track project's audit as a form, with recorded verdicts and review files. |
| `data/audits.json` | Generated. Every track project's audit questions, split into sections, with bonus flags. |
| `workspace.html` | Coding workspace: write a JavaScript exercise and run its official tests in the browser. |
| `js/runner.js` | Web Worker that runs the official tests; a browser re-implementation of upstream `test.mjs`. |
| `js/markdown.js` | Shared escaping Markdown renderer (statements, audits). |
| `tests/js/` | Official 01Edu JS tests, byte for byte from the pinned upstream commit, with `SOURCE-MANIFEST.json`. |
| `data/workspace.json` | Generated. Which exercises have a test, and whether it runs in the browser. |
| `../supabase/functions/tutor/` | Edge Function behind the AI tutor: auth, daily limit, model call, solution guard. |
| `js/github.js` | GitHub: read linked repositories; with a connected account, create repositories and write files. |
| `account.html` | Sign in, sign out, sync status, delete synced data. |
| `js/sync.js` | Imported by every page: keeps the browser stores in step with the learner's account. |
| `js/backend.js` | Supabase project URL and **publishable** key. Empty `url` turns sync off. |
| `library.html` | Knowledge library: search concepts and cited resources across all guides. |
| `data/library.json` | Generated. Skills and resources extracted from every guide. |

## What the Galaxy image is, and is not

The topology comes from a Galaxy screenshot supplied by the repository owner. It establishes
**visible grouping and visual order**. It is **not** a machine-readable export: it carries no node
identifiers, unlock edges, prerequisite conditions or difficulty, and the names were read by eye.

88 of the 89 transcribed names resolve to real directories; the exception is `make-your-own`,
already recorded as absent from the pinned upstream repository. Placement stays `reconstructed`
in [`GALAXY-PLACEMENT-REGISTER.md`](../curriculum/GALAXY-PLACEMENT-REGISTER.md) — drawing the map
does not verify it.

## Guardrail

`scripts/validate_platform_index.py` runs in CI and fails if the committed index no longer matches
a fresh build, if any Galaxy node points at a missing file, or if the view model and index disagree.
So the platform cannot silently drift from the curriculum it claims to describe.

## Progress tracking

`dashboard.html` tracks the 834 trackable items (392 required, 133 optional, 309 specialisation)
against the recommended path, and shows what to do next. Ticks live in `localStorage` for that
browser only: not uploaded, not shared between devices, erased by clearing site data. Shared
reference documents such as `good-practices` are flagged `reference` in the index and are not
trackable, since there is nothing to complete.

## Knowledge library

`library.html` searches what the guides already say. `build_index.py` reads the
**Skills, Tech Stack & Concepts** and **Learning Resources** sections of all 834 guided pages (699 Piscine exercises and 135 track projects), so
nothing in the library is written separately and it cannot disagree with the guides.

- **Concepts** finds exercises and projects by what they teach, with their stack, prerequisites,
  difficulty and resources.
- **Resources** lists the 839 distinct links the guides cite, most-cited first, each with the
  exercises that cite it.

Guides spell their skill fields many ways, such as "Concepts" or "Core skills and concepts". The
build groups them by keyword for display and keeps the original label beside every value.

## Competency engine

`competencies.html` shows the fourteen graduate competencies from section 14 of the project
overview, and how far the learner's ticked work has built each one.

- **Names are quoted; the mapping is ours.** The competency names come verbatim from the overview.
  Which exercises and projects build which competency is editorial inference, written as rules in
  `data/competencies.json`: whole Piscines or tracks, plus keywords matched in each guide. Every
  mapped item records the rule that matched it, so any mapping can be audited and corrected.
- **All 834 items build at least one competency.** One item can build several.
- **Levels** run Not started, Developing, Practised, Demonstrated. Demonstrated needs a ticked track
  project, because projects are the peer-audited work. The thresholds live in the JSON.
- **Next step** for each competency is the first unticked mapped item in the recommended order.
  Once a competency is Practised, it suggests the next project instead.
- **Ticks are self-reported.** Demonstrated means a ticked audited project. A project is also
  marked *peer-audited* once a passed peer audit of it is recorded on the audits page; self-checks
  never count.

CI fails if the map is stale, if a competency name stops matching the overview's wording, if a
rule names a Piscine or track that does not exist, if any item builds no competency, or if a
competency could never reach Demonstrated.

## Portfolio generator

`portfolio.html` turns the learner's ticked **track projects** into a shareable page. Track
projects are the peer-audited engineering work; Piscine exercises are practice and are left out.

- Each project shows its statement's title, its track, a summary from its guide and the
  competencies it builds. The learner can add a repository link and a note, write the summary in
  their own words, or leave a project out.
- Practised and Demonstrated competencies are listed with their level, computed by the same
  shared module as the competencies page, so the two pages cannot disagree.
- Export by printing to PDF (the editor is hidden in print) or downloading Markdown.
- Details, links and notes stay in `localStorage` for that browser and are never uploaded.
- Only `http(s)` links are ever rendered, and learner text is escaped in both the page and the
  Markdown. Every output ends with a line saying completion and levels are self-reported.

## Peer audits

`audits.html` turns the audit file of each of the 132 audited track projects into a form. The
questions are not rewritten: `build_index.py` reads each `audit/README.md` and splits it the way
01Edu audits are written.

- Level-6 headings are the **questions** (2,449 in all). Level-1 to 4 headings open sections such as
  Functional or Bonus. Everything above a question (steps, commands, expected output) is shown with
  it. Code blocks are never read as headings.
- A question is a **bonus** when it starts with `+` or sits in a section titled Bonus or marked
  (Optional): 337 are. Bonus answers are recorded but never fail a review.
- Some audits, mostly in the AI track, state a section's criteria only as text ("The question 1 is
  validated if ..."). Each such section gets **one check added by the platform**, labelled as such
  on the form: 76 in all.
- **Pass rule:** every required check answered Yes. The rule is the platform's, written into
  `audits.json`, and the page shows it.

A review records its kind, names, date, every answer and note, and the **audit version** (a hash of
the audit file), so a review is flagged if the audit changes later.

**How a peer audit works without a server.** The auditor opens the page on their own copy, picks
"I audited another learner", records the review and exports a file. The learner imports it, and it
becomes a peer audit of their project. On import the verdict is recomputed from the answers, never
taken from the file, and unknown question ids are dropped. A passed peer audit marks the project
*peer-audited* on the competencies page and adds an audit line to the portfolio. Self-checks are kept
but never count as evidence.

Reviews stay in `localStorage` (`galaxy-audits-v1`). The platform cannot confirm who filled a form,
only that its answers match the audit, and every page that shows a result says so.

CI fails if `audits.json` is stale, if an audited project is missing from it, or if any project's
form would have no required check (so that any review would pass).

## Coding workspace

`workspace.html` lets a learner write a JavaScript exercise beside its statement and run the
**official 01Edu tests** against it, in the browser.

- **The tests are the originals.** `platform/tests/js/` holds 199 test files copied byte for byte
  from `01-edu/public` at the commit the curriculum is pinned to, `cf255dd`. Each file's git blob
  hash was checked against the upstream tree when copied, and `SOURCE-MANIFEST.json` records its
  SHA-256. CI fails if any file drifts. They cover every exercise with an upstream test in the JS
  (98 of 115), Legacy Beginner (89 of 98) and AI.GO (12 of 22) Piscines.
- **The runner is ours.** Upstream runs tests with `js/tests/test.mjs` under Node. `js/runner.js`
  re-implements its two modes that need no Node, function (`_test.js`) and inline (`.json`), in a
  Web Worker. It keeps the same tools (`eq`, `fail`, `wait`, ...), the same way of joining learner
  code to the test, the same stop at the first failing test, and the same refusal of code that
  contains `import`.
- **Checked against the original.** For all 184 browser-runnable exercises, the same solutions
  (empty, throwing, using `import`, partly correct, correct) were run through upstream `test.mjs`
  in Node and through `runner.js` in Chrome. Pass or fail, and the number of tests passed before
  the first failure, matched in all 562 runs.
- **15 exercises run locally.** 14 tests drive a headless browser with Puppeteer and one reads
  files with Node's `fs`. The page still offers the editor and shows the commands to run the
  official tester.
- **Safety.** Code runs in a worker, never in the page. A run is stopped after 20 seconds, so an
  infinite loop cannot freeze the tab.
- **State.** Code is saved as you type, and passed exercises are recorded, in `galaxy-workspace-v1`.
  This store syncs with the account like the others. Passing offers to tick the exercise on the
  dashboard, and the dashboard links each of these exercises to the workspace.

Passing the tests shows behaviour, not code quality, so it is no substitute for a peer audit.

## AI tutor

The workspace has an **Ask the tutor** panel. A signed-in learner asks about the exercise in front of
them and gets hints, not solutions.

- **Server side.** The browser calls the Supabase Edge Function `tutor`
  ([`supabase/functions/tutor/index.ts`](../supabase/functions/tutor/index.ts)), which holds the model
  key as a secret, so no key ever reaches a browser.
- **Provider.** Google **Gemini** (free tier, `gemini-3-flash-preview`) whenever a Gemini key secret
  exists: `GEMINI_API_KEY`, or any secret whose name contains GEMINI (the project's is
  `GERMINI_API_KEY`). Otherwise OpenAI (`OPENAI_API_KEY`, `gpt-5.4-mini`). Both go through the
  OpenAI-style chat completions API, which Gemini also serves. `TUTOR_PROVIDER`, `GEMINI_MODEL` and
  `OPENAI_MODEL` secrets change this without redeploying. The function logs the provider, model and
  secret *names* (never values) when it starts.
- **Free-tier privacy.** Under the [Gemini API terms](https://ai.google.dev/gemini-api/terms), content
  sent on the free tier may be used, and reviewed by people, to improve Google's products. The tutor
  panel tells learners this beside the question box and asks them not to include personal information.
- **What it sees.** The exercise statement, the question, the last six turns of the conversation,
  and the learner's code and last test result only when they tick "Share my code". Every field has a
  size cap. Conversations are not stored.
- **How it is told to behave.** Guide, don't solve: explain the concept, point at the relevant part of
  the statement or the failing test, ask a leading question. It never writes a complete solution,
  even when asked. Statement, code and test output are marked as data, never as instructions. The
  rule is repeated beside each question, naming what the learner must write.
- **Server-side guard.** Instructions alone were not enough: in the first test, asked for "the full
  working code", the model wrote it. So the function reads the names the statement asks for (169
  of the 199 workspace statements name them, e.g. "a function named `abs`", "- `smalls`",
  "`is.num`"). If an answer has code defining one, the model is asked once more, and any such code
  still left is removed before the learner sees it.
- **Who and how much.** Only signed-in learners. The function verifies the session with Supabase Auth,
  then takes one question from the learner's allowance of **20 a day** (UTC), counted in the
  `tutor_usage` table by `tutor_take()`. Learners can read their count but cannot change it, call a
  refund, or raise the limit (all tested). A question still counts if the model call fails.
- **Spending.** The Gemini free tier costs nothing; Google rate-limits it, and a learner sees "busy"
  when the limit is hit. On a paid provider the hard ceiling is the account's monthly budget, and
  the daily allowance stops one learner using it up.

## GitHub integration

Learners can **sign in with GitHub**, then create repositories and save their solutions into them.
Reading public repositories also works without signing in.

- **Sign in with GitHub** (`account.html`). Supabase's GitHub provider sends the learner to GitHub,
  which asks them to allow the **`repo`** scope (`githubScopes` in `js/backend.js`). That scope
  covers public and private repositories; GitHub offers nothing narrower that includes private ones.
  Supabase returns the session and the GitHub token in the URL fragment. `sync.js` stores them and
  removes them from the address bar at once.
- **Where the token lives.** In this browser only (`galaxy-github-token-v1`). It is never synced
  to the platform's database and is only ever sent to `api.github.com`. Signing out or "Disconnect
  GitHub" forgets it; a revoked or expired token is detected (401) and forgotten too.
- **Exercises → GitHub** (`workspace.html`). "Save to GitHub" writes the editor's code to one
  repository per Piscine (default `piscine-js`, `piscine-legacy-beginner`, `piscine-ai-go`;
  private by default, created on first save with a README) as `<exercise>.js` at the root. That is
  the layout the official tester reads (`node test.mjs <repo> <exercise>`). An unchanged file is
  not committed again; the commit message says when the code passed all official tests in this
  session; the page shows whether the editor is up to date with GitHub.
- **Projects → GitHub** (`portfolio.html`). "Create a repository on GitHub" makes a repository for a
  track project (named after it, private by default, with a README) and links it. The project's
  code is written outside the platform, so the learner pushes it there with git.
- **Reading.** Linked repositories show their latest commit and languages in the portfolio; peer
  audits can record the repository and commit audited ("Latest" fills it in). Signed in, these
  requests use the learner's token, so private repositories work and the limit rises from 60 to
  5,000 requests an hour; signed out, only public repositories can be read.

**Setup by the project owner, once.** Sign in with GitHub works only after:

1. On GitHub: *Settings → Developer settings → OAuth Apps → New OAuth App*. Homepage URL: where the
   platform is served. **Authorization callback URL:**
   `https://cxwwkwmmuktcloqgxzwt.supabase.co/auth/v1/callback`. Then generate a client secret.
2. In Supabase: *Authentication → Sign In / Providers → GitHub*: enable it and paste the client ID
   and secret.
3. In Supabase: *Authentication → URL Configuration*: add every address the platform is served
   from to **Redirect URLs**, e.g. `http://127.0.0.1:8777/**` and `http://localhost:8777/**`.

GitHub vouches for the learner's email, so GitHub sign-ins need no confirmation email.

### Sign in with Google

`account.html` also offers **Continue with Google**, for learners who only want an account. Google
shares name and email only; its token is never kept (only a GitHub token, recognised by its `gho_`
prefix and the button the learner pressed, is stored). A learner can sign in with Google and still
connect GitHub later. Supabase links identities that share a verified email, so the same person
signing in with Google, GitHub or email reaches the same account.

The page reads Supabase's public auth settings and shows only the providers that are switched on:
an unconfigured provider would otherwise answer with a bare error page.

**Setup by the project owner, once:**

1. In Google Cloud Console: *APIs & Services → OAuth consent screen*: user type External, app name,
   support email; scopes `openid`, `email`, `profile`. Then *Credentials → Create credentials →
   OAuth client ID → Web application*, with **Authorized redirect URI**
   `https://cxwwkwmmuktcloqgxzwt.supabase.co/auth/v1/callback`.
2. In Supabase: *Authentication → Sign In / Providers → Google*: enable it and paste the client ID
   and secret.
3. The Redirect URLs added for GitHub cover Google too.

## Accounts and sync

Signing in on `account.html` makes a learner's dashboard ticks, workspace code, portfolio and audit reviews follow
them between devices. Signed out, nothing changes: every page runs from `localStorage` as before.

- **Backend.** A free-plan Supabase project, `learning-platform` (EU, Ireland). One table,
  `learner_state`, holds one JSON row per learner per store (`progress`, `portfolio`, `audits`,
  `workspace`).
  Its definition is in [`supabase/migrations/`](../supabase/migrations/).
- **Isolation.** Row-level security limits every request to the signed-in learner's own rows.
  Anonymous requests are refused, the key column only accepts the four store names, and each row
  is capped at 1 MB. Tested against the live project: a second account could not read, overwrite
  or delete the first account's rows.
- **No client library.** `sync.js` calls Supabase's REST endpoints with `fetch`. The publishable
  key in `backend.js` is meant to be public; CI fails if a secret or service-role key ever appears
  under `platform/`.
- **Merging.** Each sync is a three-way merge against the last state both sides agreed on. A change
  made on one device is kept, including unticks and deleted reviews. If the same value changed on
  two devices, the device that syncs last keeps its version. Reviews merge one by one, by id.
- **When it syncs.** On every page load; within about four seconds of any local change; and when
  a tab becomes visible again. Pages read their stores once at load, so if another device's changes
  arrive, the page reloads (or, while you are typing, the Account link shows an amber dot).
- **Leaving.** Sign out keeps this browser's copy unless you tick the box to clear it. "Delete my
  synced data" removes the server rows and pauses automatic sync until you press Sync now.

**One dashboard setting decides who can sign up.** Supabase asks new accounts to confirm their
email, and its built-in mailer only delivers to the project team's own addresses (a few per hour).
So, as configured, only the owner can create an account. To open sign-up to learners, either:

1. add a custom SMTP provider (Authentication → Emails → SMTP Settings) and set the Site URL to
   where the platform is served, or
2. turn off "Confirm email" (Authentication → Sign In / Providers → Email). Anyone could then
   register any address, which matters little here because an account only ever holds its own
   progress.

The free plan pauses a project after a week with little activity. A paused project only stops
sync; the pages keep working locally, and the project resumes from the Supabase dashboard.

## Not built yet

Automated tests for Go, Rust and the track projects · administration.
