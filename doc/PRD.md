# 01Edu Galaxy Learning Platform

Product Requirements Document (PRD) — full scope: curriculum reconstruction and learning platform

| | | | |
|---|---|---|---|
| **Version** | 1.1 (redesign, evidence-based completion, Audit me) | **Date** | 27 November 2026 |
| **Status** | Living document: describes what is built and what is next | **Repository** | github.com/Vict1111-code/learning-platform (private) |
| **Curriculum release** | v1.0 (tagged) | **Platform** | 9 modules on `master` (PRs #26–#34) |

**Status legend used throughout:** **BUILT** on `master` and verified · **PARTIAL** built with a stated gap · **PLANNED** not started; needs a decision or work. All counts in this document were read from the repository's generated data and CI validators on 27 November 2026.

### Contents

1. Executive summary
2. Problem and opportunity
3. Vision, goals and non-goals
4. Users and personas
5. Product scope
6. The curriculum (content product)
7. Platform: functional requirements
8. Non-functional requirements
9. System architecture
10. Data model and storage
11. Integrations and third parties
12. Security and privacy
13. Quality assurance and validation
14. UX and design direction
15. Success metrics
16. Roadmap and release plan
17. Risks and mitigations
18. Open decisions
19. Appendices

## 1. Executive summary

The project reconstructs the 01Edu software-engineering curriculum (the "Galaxy") into an independently navigable, source-backed curriculum, and builds an interactive learning platform on top of it. Learners follow a recommended path through Piscines (intensive foundation programmes) and engineering tracks, practise in an in-browser workspace against the official tests, get hints from an AI tutor, run structured peer audits, build a competency profile and portfolio, and save their solutions to their own GitHub repositories.

**Where it stands.** The curriculum reached release v1.0: 699 Piscine exercises across 12 Piscines and 135 track projects across 15 tracks, with original statements and audits preserved byte for byte and every page carrying an editorial study guide. The platform has nine working modules: Galaxy map, Dashboard, Workspace with AI tutor, Competencies, Peer audits, Portfolio, Knowledge library, Accounts with cross-device sync, and GitHub integration. Sign-in works with email, GitHub and Google.

**What is next.** A UI/UX redesign around the learner's journey (built on a shared design system), public hosting, automated tests for Go and Rust, and administration for cohorts. Section 18 lists the decisions these need.

## 2. Problem and opportunity

- **Fragmented source material.** The original curriculum is spread across repositories and archives, without machine-readable progression, prerequisites or difficulty. Learners outside an 01Edu campus have no guided way through it.
- **Statements without teaching support.** Original exercises state *what* to build, not what to learn first or where to learn it. Self-taught learners stall.
- **Assessment depends on a campus.** 01Edu's model relies on automated testers and peer audits run on its own infrastructure. Independent learners cannot run either easily.
- **Opportunity.** A faithful, well-documented reconstruction plus a lightweight platform gives anyone a project-based, competency-driven path from first program to specialisation, at near-zero running cost.

## 3. Vision, goals and non-goals

> **Vision.** A comprehensive, open, project-driven and competency-based software-engineering education ecosystem that lets learners independently acquire the knowledge, practical experience and professional competencies needed for real-world software systems.

### 3.1 Goals

| ID | Goal | How we know |
|---|---|---|
| G1 | Preserve the original curriculum faithfully and traceably. | Byte-for-byte preservation checked in CI; every editorial addition marked as such. |
| G2 | Make the curriculum studyable without a campus: ordered path, guides, resources. | Every exercise and project has a guide (834/834); recommended path published. |
| G3 | Let learners practise and check their work themselves. | Official tests runnable in the browser; peer-audit forms for every audited project. |
| G4 | Make progress and competence visible and portable. | Competency levels, portfolio export, solutions in the learner's GitHub. |
| G5 | Keep running cost near zero and the system simple. | Static front end; free-tier backend; no build toolchain. |
| G6 | Be honest about evidence. | Inferred data (placement, competency mapping) always labelled; nothing claims "verified" without proof. |

### 3.2 Non-goals (for now)

- Replacing 01Edu's official platform, certification or campus operations.
- Claiming official Galaxy unlock rules: no authoritative export exists, so placement stays "reconstructed".
- Running learners' Go, Rust or project code on a server (needs a sandbox decision; see §18).
- Analytics or tracking of learners. None is collected today.
- The Graphics branch, which appears on the Galaxy image but has no track in the sources (parked by the owner).

## 4. Users and personas

| Persona | Who | Needs | Served by |
|---|---|---|---|
| **Self-taught beginner** | Starting from zero, studying alone. | A clear first step, small wins, explanations, hints without spoilers. | Recommended path (Piscine Go first; AI.GO and Legacy Beginner optional warm-ups), guides, workspace, tutor. |
| **Piscine learner** | Working through Go, JS or Rust Piscines. | Know what is next, test solutions, track progress, keep code safe. | Dashboard, workspace with official tests, Save to GitHub, sync. |
| **Track builder** | Doing multi-week projects (Imperative, Full Stack, specialisations). | Statement, audit criteria, resources, a repository, evidence of quality. | Galaxy, library, audits, portfolio, project repositories. |
| **Peer auditor** | A fellow learner reviewing someone's project. | A structured checklist, a record of what was audited, a way to send results. | Peer-audit forms, commit recording, review export/import. |
| **Curator / owner** | Maintains the curriculum and platform. | Confidence the content is faithful; low cost; control over who uses what. | CI validators, AGENT.md handover, Supabase project; admin **PLANNED**. |
| **Contributor** | Improves guides, fixes links, adds modules. | Clear structure, fast checks, documented conventions. | README files, 38 CI checks, single generator script. |

## 5. Product scope

The product has two layers that ship together but are kept separate in the repository:

1. **The curriculum** (`curriculum/`): the reconstructed content, guides, manifests and registers. Usable on its own on GitHub.
2. **The platform** (`platform/` + `supabase/`): static web pages that read generated data, plus a small backend for accounts, sync and the tutor.

| Overview module (PDF §13) | Status | Where |
|---|---|---|
| Interactive Galaxy | **BUILT** | `index.html` |
| Dashboard and competency engine | **BUILT** | `dashboard.html`, `competencies.html` |
| AI tutor and adaptive learning | **PARTIAL** | Tutor in `workspace.html`; adaptive recommendations limited to "next step" |
| Coding workspace | **PARTIAL** | `workspace.html`: JavaScript only (184 exercises in browser) |
| Assessment and peer audits | **PARTIAL** | `audits.html`; automated evaluation only for JS |
| GitHub integration | **BUILT** | Sign in with GitHub, Save to GitHub, project repositories |
| Knowledge library | **BUILT** | `library.html` |
| Portfolio generator | **BUILT** | `portfolio.html` |
| Administration | **PLANNED** | — |

## 6. The curriculum (content product)

### 6.1 Inventory

| Unit | Count | Notes |
|---|---|---|
| Piscines | 12 | AI, AI.GO, Blockchain, DevOps, Flutter, Go, Java, JavaScript, Legacy Beginner, Rust, UI, UX |
| Piscine exercises | 699 | Grouped into progressive quests; exam banks and raids kept separate |
| Engineering tracks | 15 | 01 Imperative Go … 14 Cloud & DevOps, 15 Java |
| Track projects | 135 | 132 with an original audit; 3 certification/document subjects without one |
| Guided pages | 834 | Every exercise and project has an editorial study guide |
| Galaxy nodes | 88 | Transcribed from the owner's Galaxy image; all resolve to real directories |

### 6.2 Content requirements

| ID | Requirement | Status |
|---|---|---|
| C-1 | Original statements and audits preserved byte for byte; editorial guides appended below a clear divider. | **BUILT** |
| C-2 | Every exercise and project has: overview, skills and concepts, prerequisites, learning resources, navigation. | **BUILT** |
| C-3 | Quests have a README with purpose, sequence and completion criteria. | **BUILT** |
| C-4 | Galaxy placement recorded per unit as verified / partially evidenced / reconstructed. Today: 0 verified, 3 partially evidenced, 24 reconstructed of 27. | **BUILT** |
| C-5 | Recommended learning progression published (owner's order): AI.GO → Legacy Beginner → Go → Algorithm → Imperative → Inner Ring → (Graphics, unmapped) → JS → Full Stack → UX/UI → Full-Stack side branch → AdminSys → Rust → Architecture → Architecture outer; then specialisations (Piscine first, then track). AI.GO and Legacy Beginner are optional (owner decision, 27 November 2026), so the path opens on Piscine Go. | **BUILT** |
| C-6 | Source attribution and licensing review. | **PLANNED** (deferred by owner) |
| C-7 | Outstanding verification tasks from the overview (Core War paths, Zappy rule contradiction, System Monitor starter ZIP, missing official projects). | **PARTIAL** |

## 7. Platform: functional requirements

Each module lists its purpose and its requirements, each with a status. A requirement marked BUILT is met on `master` and was verified as described in §13. Requirement IDs are stable for tracking.

### 7.1 Galaxy map

Visual entry point: a radial map of branches and nodes; each node opens its statement.

| ID | Requirement | Status |
|---|---|---|
| GX-1 | Render all 14 transcribed branches and 88 nodes from generated data. | **BUILT** |
| GX-2 | Every node links to the real statement in the repository; CI fails on a broken node. | **BUILT** |
| GX-3 | Show the learner's progress on the map: owner-designed Galaxy (CORE, inner ring Go/JS/Rust, outer orbit); each node's ring and glow grow with completed work; the current stage pulses; locked nodes show a lock. | **BUILT** |

### 7.2 Dashboard (progress tracking)

| ID | Requirement | Status |
|---|---|---|
| DB-1 | Track 834 items against the recommended path (392 required, 133 optional, 309 specialisation). | **BUILT** |
| DB-2 | Items complete from evidence, not ticks (tests passed; checklist + solution on GitHub; verified audit). Old ticks kept read-only as "self-marked". | **BUILT** |
| DB-5 | Unlocking: each step of the recommended path opens the next at 80% of its items; optional steps never block; specialisations open after the required core path. | **BUILT** |
| DB-3 | Link each testable exercise to the workspace ("code"). | **BUILT** |
| DB-4 | "Continue where you left off": Home hero and Dashboard Continue Learning, Your Journey, Recent Activity. | **BUILT** |

### 7.3 Coding workspace

Statement beside an editor; runs the official 01Edu tests in the browser.

| ID | Requirement | Status |
|---|---|---|
| WS-1 | 199 exercises with official tests (JS 98/115, Legacy Beginner 89/98, AI.GO 12/22); tests vendored byte for byte from `01-edu/public` at the pinned commit, with a SHA-256 manifest enforced by CI. | **BUILT** |
| WS-2 | Browser runner re-implements the official tester's function and inline modes in a Web Worker; matches the official Node tester on 562/562 parity runs. | **BUILT** |
| WS-3 | Stop runaway code after 20 seconds; show failing test, error and console output. | **BUILT** |
| WS-4 | 15 Node-only exercises show how to run the official tester locally. | **BUILT** |
| WS-5 | Code saved as the learner types; passing offers to tick the exercise. | **BUILT** |
| WS-6 | Code editor with line numbers and dependency-free syntax highlighting (`js/highlight.js`). | **BUILT** |
| WS-8 | All 699 Piscine exercises open in the workspace; exercises without browser tests complete with a checklist plus the solution saved to GitHub. | **BUILT** |
| WS-7 | Go, Rust and shell exercises with automated tests (requires a server sandbox; upstream has no official Go/Rust tests in the pinned source). | **PLANNED** |
| WS-7a | Run (output only) for Go and Rust exercises: Edge Function `run` forwards the code to the public Go / Rust Playground (100 runs a day per learner, `run_usage`); Go `package piscine` files run with the statement's usage `main.go`, and a stand-in `z01.PrintRune` is supplied. A run never completes an exercise. Shell is not covered. | **BUILT** |

### 7.4 AI tutor

| ID | Requirement | Status |
|---|---|---|
| TU-1 | Signed-in learners ask questions about the open exercise; answers are hints, never full solutions. | **BUILT** |
| TU-2 | Model key held server-side (Supabase Edge Function `tutor`); provider Google Gemini free tier (`gemini-3-flash-preview`), OpenAI as fallback; model changeable by secret. | **BUILT** |
| TU-3 | Server-side solution guard: detects code defining what the statement asks for (169 of 199 statements), retries once, strips what remains. | **BUILT** |
| TU-4 | Learner code and test output sent only when the learner opts in; free-tier data-use notice shown beside the question box. | **BUILT** |
| TU-5 | 20 questions per learner per UTC day, enforced in the database; cannot be reset from the browser. | **BUILT** |
| TU-6 | Tutor on track projects (new project page, `project.html`, shared `js/tutor.js`); skill-gap recommendations ("Recommended for you" on Competencies: the least-practised competencies and the next open item for each, preferring the required path). Tutor in the library not built. | **PARTIAL** |

### 7.5 Competency engine

| ID | Requirement | Status |
|---|---|---|
| CP-1 | The 14 graduate competencies, named verbatim from the overview; levels Not started / Developing / Practised / Demonstrated. | **BUILT** |
| CP-2 | Editorial mapping rules (units + keywords) map all 834 items; each mapping records the rule that matched; CI checks reachability. | **BUILT** |
| CP-3 | Projects with a passed peer audit marked "peer-audited"; self-checks never count. | **BUILT** |
| CP-4 | Levels that require evidence (passed audit, passing tests) rather than self-reported ticks. | **BUILT** |

### 7.6 Peer audits

| ID | Requirement | Status |
|---|---|---|
| PA-1 | Every audited project's audit as a form: 132 projects, 2,112 required and 337 bonus questions, plus 76 platform-added checks (labelled) for criteria-only sections. | **BUILT** |
| PA-2 | Pass rule: every required check Yes; bonus never fails. Stated as the platform's rule. | **BUILT** |
| PA-3 | Review kinds: peer audit of my project, self-check, audit given to another learner; export/import review files; verdict recomputed on import. | **BUILT** |
| PA-4 | Record the repository and the exact commit audited ("Latest" from GitHub). | **BUILT** |
| PA-6 | "Audit me": server-verified project audit (question fingerprints, GitHub checks, AI review of code-checkable questions; runtime questions self-answered and labelled); results only the server can write. Completes the project. | **BUILT** |
| PA-5 | Online audit requests and matching between signed-in learners (no file exchange). | **PLANNED** |

### 7.7 Portfolio

| ID | Requirement | Status |
|---|---|---|
| PF-1 | Shareable page of completed track projects with summaries, competencies, notes and repository links; print to PDF; Markdown export. | **BUILT** |
| PF-2 | GitHub facts per repository (latest commit, languages) and audit evidence including the commit audited. | **BUILT** |
| PF-3 | Create a project repository on GitHub and link it. | **BUILT** |
| PF-4 | Public, hosted portfolio URL per learner. | **PLANNED** |

### 7.8 Knowledge library

| ID | Requirement | Status |
|---|---|---|
| LB-1 | Search concepts across 834 guides; 839 distinct resources (722 external, 117 internal), 2,216 citations, most-cited first. | **BUILT** |
| LB-2 | Generated from the guides themselves, so it cannot disagree with them; CI checks coverage. | **BUILT** |

### 7.9 Accounts and sync

| ID | Requirement | Status |
|---|---|---|
| AC-1 | Sign up / sign in with email and password, GitHub or Google; only providers enabled in Supabase are shown. Sign-in page: welcome panel, Sign in / Create account tabs, password show/hide, strength meter and confirmation, Caps Lock warning, "Last used" method, forgot-password and set-new-password flow, resend confirmation, plain-language errors, and a return to the page that sent the learner (`?next=`). | **BUILT** |
| AC-2 | Everything works signed out (browser storage only). | **BUILT** |
| AC-3 | Signed in: ticks, workspace code, portfolio and audit reviews sync across devices by three-way merge (deletions propagate). | **BUILT** |
| AC-4 | Sign out with optional local clear; delete synced data (pauses sync until the learner syncs again). | **BUILT** |
| AC-5 | Email sign-up for everyone requires custom SMTP or disabling email confirmation (built-in mailer reaches only the project team). GitHub and Google sign-ups are unaffected. | **PARTIAL** |
| AC-6 | Account deletion by the learner (self-service): Account → Sync → Delete account, typed confirmation; Edge Function `account` deletes the user and the database cascades their rows. | **BUILT** |

### 7.10 GitHub integration

| ID | Requirement | Status |
|---|---|---|
| GH-1 | Sign in with GitHub requesting the `repo` scope (public and private repositories), chosen by the owner. | **BUILT** |
| GH-2 | Save to GitHub from the workspace: one repository per Piscine (default `piscine-<slug>`, private), `<exercise>.js` at the root (the official tester's layout); unchanged files not recommitted; up-to-date indicator. | **BUILT** |
| GH-3 | Create project repositories from the portfolio. | **BUILT** |
| GH-4 | Read linked repositories (public without sign-in; private with the learner's token). | **BUILT** |
| GH-5 | End-to-end test with a real GitHub account (providers verified as configured; a human login is needed for the final step). | **PARTIAL** |
| GH-6 | "Save all to GitHub" on the Workspace page (every passed or confirmed exercise not yet on GitHub in its latest version); "Load from GitHub" in the editor. | **BUILT** |

### 7.11 Administration

| ID | Requirement | Status |
|---|---|---|
| AD-1 | Admin role; list learners and aggregate progress (privacy-preserving). | **PLANNED** |
| AD-2 | Cohorts: group learners, set a path, see cohort progress and audit activity. | **PLANNED** |
| AD-3 | Curriculum versions: which release a learner studies; migration notes when content changes. | **PLANNED** |

## 8. Non-functional requirements

| Area | Requirement | Status |
|---|---|---|
| Simplicity | Static HTML/JS pages, no framework, no build step; one Python generator for all data. | **BUILT** |
| Offline-first | All learning features work without an account or network backend; the backend only adds sync, tutor and GitHub. | **BUILT** |
| Performance | Pages load their own data only (largest: library, ~0.7 MB); code runs in a worker. | **BUILT** |
| Responsiveness | Usable at 390 px phone width without horizontal scrolling (verified per module). | **BUILT** |
| Accessibility | Visible focus, labelled controls, live regions for status. Target: WCAG 2.2 AA audit. | **PARTIAL** |
| Cost | Free tiers only: Supabase Free, Gemini API free tier, GitHub API. | **BUILT** |
| Reliability | Free Supabase projects pause after ~7 days of low activity; pages keep working locally while paused. | **PARTIAL** |
| Honesty | Every inferred mapping and self-reported result labelled as such on the page that shows it. | **BUILT** |

## 9. System architecture

| Layer | What it is |
|---|---|
| Curriculum | `curriculum/`: Markdown statements, audits, guides, manifests, registers, AGENT.md handover. |
| Generator | `platform/build_index.py` walks the curriculum and writes all platform data: curriculum index, Galaxy view, library, competency map, audits, workspace index. |
| Front end | Eight static pages in `platform/` plus shared modules: `progress.js` (levels), `markdown.js` (safe rendering), `runner.js` (test worker), `sync.js` (auth + sync), `github.js` (GitHub), `backend.js` (config). |
| Backend (Supabase, EU) | Auth (email, GitHub, Google); Postgres tables `learner_state` and `tutor_usage` under row-level security; Edge Functions `tutor`, `audit` and `account`. Migrations and function source in `supabase/`. |
| External APIs | Google Gemini (tutor), GitHub REST API (repositories), OpenAI (fallback, currently without credit). |
| CI | GitHub Actions workflow `validate-curriculum.yml` running 38 checks on every pull request. |

**Serving.** The repository root is served over HTTP (statement links resolve from it). Locally: `python3 -m http.server 8777`, then `http://127.0.0.1:8777/platform/`. Public hosting is an open decision (§18).

## 10. Data model and storage

### 10.1 Browser storage (per learner, per browser)

| Key | Holds | Synced |
|---|---|---|
| `galaxy-progress-v1` | Ticked items (statement path → true) | Yes |
| `galaxy-workspace-v1` | Code per exercise, passed exercises, GitHub save records and repository choices | Yes |
| `galaxy-portfolio-v1` | Name, headline, links, per-project notes and repositories | Yes |
| `galaxy-audits-v1` | Recorded reviews (answers, notes, verdict, audit version, repository, commit) and drafts | Yes |
| `galaxy-session-v1` | Supabase session tokens | No |
| `galaxy-github-token-v1` | GitHub access token (only after GitHub sign-in) | Never |
| `galaxy-github-cache-v1` | Cached public repository facts (1 hour) | No |

### 10.2 Database (Supabase Postgres)

| Table | Columns | Access |
|---|---|---|
| `learner_state` | user_id, key (progress \| portfolio \| audits \| workspace), value (JSON, ≤ 1 MB), updated_at | Each learner reads/writes only their rows; anonymous access revoked. |
| `tutor_usage` | user_id, day (UTC), questions | Learners read their own count; only `tutor_take()` changes it. |

## 11. Integrations and third parties

| Service | Used for | Plan and limits |
|---|---|---|
| Supabase | Auth, database, Edge Function | Free plan: 2 active projects per org, 500 MB DB, 50,000 MAU, 500,000 function calls; pauses when idle. |
| Google Gemini API | AI tutor | Free tier, rate-limited; free-tier content may be used and reviewed by Google to improve products. |
| GitHub | Sign-in, repositories, public repository facts | OAuth app owned by the project; REST API 60 req/h unsigned, 5,000 req/h signed in. |
| Google | Sign-in | OAuth client (email, profile). |
| OpenAI | Tutor fallback | Key configured; account has no credit. |
| 01-edu/public | Source of official JS tests (vendored) | Upstream repository now archived; pinned commit `cf255dd` is its final head. |

## 12. Security and privacy

- **Least data.** The backend stores only the learner's own platform stores and a daily tutor count. No analytics.
- **Row-level security** on every table; tested with two accounts (cross-reads, writes and deletes refused).
- **No secrets in the browser.** Only Supabase's publishable key ships; CI fails if a secret or service-role key appears under `platform/`. Model keys live only as Edge Function secrets.
- **GitHub token.** Broad (`repo`) by owner's choice; kept only in the learner's browser, sent only to GitHub, removed on sign-out, disconnect or revocation. Risk noted in §17.
- **Untrusted text.** All learner and curriculum text is escaped before rendering; only http(s) links are produced; imports are validated and verdicts recomputed.
- **Learner code** runs in a Web Worker with a time limit, never in the page.
- **AI.** Tutor treats statements, code and test output as data, not instructions; learners are told that free-tier content may be used by Google and asked not to share personal information.

## 13. Quality assurance and validation

- **38 CI checks** on every pull request: byte-preservation of originals, links, assets, audit completeness, Galaxy placement register, navigation footers, generated-data freshness, competency mapping, vendored test hashes, secret-key guard.
- **Negative tests**: each new gate is shown to fail on a deliberately broken input before it is trusted.
- **Parity testing**: browser test runner vs official tester (562/562 agreement).
- **Browser testing**: headless Chrome flows for every module, including hostile input and phone width.
- **Live backend tests**: RLS isolation, two-device sync, tutor limit, tutor behaviour on solution requests and prompt injection.
- **Handover**: `curriculum/AGENT.md` records every decision, verification and open issue by date.

## 14. UX and design direction

### 14.1 State before the redesign

Fast, consistent dark theme, keyboard-visible, phone-safe. Built module by module, which leaves these problems:

1. No clear entry point or "continue where you left off"; first page is a dense map.
2. Eight equal navigation tabs; no hierarchy; wraps to three rows on phones.
3. One exercise is spread over statement, workspace, dashboard and library.
4. No shared design system: each page carries its own styles, which drift.
5. Provenance text at full weight on every page.
6. Long dropdown pickers; plain-text code editor; dark mode only.

### 14.2 Direction (implemented 27 November 2026 to the owner's 9-screen design)

| ID | Change | Priority |
|---|---|---|
| UX-C | **Shared design system**: one stylesheet of tokens (colour, type, spacing) and components; light and dark themes. | **BUILT** (`css/app.css`) |
| UX-A | **Journey-based information architecture**: sidebar Home · Dashboard · Curriculum · Workspace · Peer Audits · Competencies · Portfolio · Library; account menu in the top bar. | **BUILT** |
| UX-B | **One page per exercise**: Statement, Guide, Workspace, Tests/Checklist and AI Tutor tabs, Save to GitHub. | **BUILT** |
| UX-D | **Polish**: searchable pickers, provenance behind "About this data", syntax highlighting and a first-visit welcome. | **BUILT** |

Open questions before design work: primary audience (solo beginners, cohorts, or both); desired feel (keep the dark "galaxy" look or brighter); review method (clickable mock-ups first, or build on a branch).

## 15. Success metrics

No analytics are collected today. These metrics can be measured from data the platform already holds (aggregated, with consent where needed) once administration exists:

| Metric | Definition | Initial target |
|---|---|---|
| Activation | New accounts that tick or pass at least one exercise within 7 days | ≥ 60% |
| Progress | Learners completing the AI.GO Piscine within 30 days of starting | ≥ 30% |
| Practice | Share of ticked JS exercises that also passed the official tests | ≥ 70% |
| Peer learning | Track projects with a recorded peer audit | ≥ 50% of ticked projects |
| Tutor value | Tutor answers containing a stripped solution (guard failures) | < 2% |
| Portability | Learners who saved at least one solution to GitHub | ≥ 40% of GitHub-connected learners |
| Quality | CI checks passing on `master` | 100% |

## 16. Roadmap and release plan

| Phase | Scope | Status |
|---|---|---|
| 0 · Reconstruction | Research, classification, semantic reconstruction, guides, validation; release v1.0. | **DONE** |
| 1 · Platform foundations | Galaxy, dashboard, library, competencies, portfolio, audits, accounts + sync, workspace, tutor, GitHub, Google. | **DONE** |
| 2 · Experience | Design system; journey-based navigation; exercise page; evidence-based completion and unlocking; Audit me. Remaining: syntax highlighting, onboarding, public hosting, real-account GitHub/Google verification. | **MOSTLY DONE** |
| 3 · Assessment at scale | Server sandbox for Go/Rust/shell tests; online audit requests and matching; evidence-based competency levels. | **PLANNED** |
| 4 · Cohorts | Administration, cohorts, curriculum versions, aggregate (privacy-preserving) metrics. | **PLANNED** |
| 5 · Evolution | New projects, technology updates, licensing review, Graphics track if sources appear (overview milestone 8). | **LONG TERM** |

## 17. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Licensing of reconstructed and vendored 01Edu material unresolved | Publication could be challenged | Keep repository private until the review (C-6) is done; attribution kept in manifests. |
| Free-tier limits (Supabase pausing, Gemini rate limits) | Sync or tutor unavailable | Offline-first design; clear "busy" messages; paid tier when usage grows. |
| Broad GitHub token in browser storage | A script injection could misuse a learner's GitHub | Strict escaping everywhere, no third-party scripts besides fonts; disconnect/revoke paths; consider a GitHub App with per-repository permissions later. |
| Tutor gives away solutions | Learning value drops | Prompt rules + server-side guard; monitor guard logs; tune per Piscine. |
| Exercise completion recorded in the browser | A determined learner could fake exercise evidence | Project verification is server-recorded; re-running tests server-side would close the gap for exercises. |
| AI review of projects | Judges only what code shows; runtime behaviour is self-answered | Each result labels self-answered questions; server-side peer audits (PA-5) to follow. |
| Upstream archived | No new official tests or fixes | Everything needed is vendored and pinned; curriculum evolves independently. |
| Email sign-up blocked by mailer | Email-only learners cannot register | GitHub/Google sign-in; or custom SMTP. |

## 18. Open decisions

| # | Decision | Options | Recommendation |
|---|---|---|---|
| 1 | Public hosting | GitHub Pages (needs paid plan for a private repo) · Netlify · Cloudflare Pages · Vercel | A free static host connected to the repository, after the licensing review. |
| 2 | Design direction | Audience, look and feel, review method (§14) | Design system first, then Home + exercise page as clickable mock-ups. |
| 3 | Code sandbox for Go/Rust | Self-hosted runner · hosted judge API · Go Playground-style service | Defer until hosting and cohorts are decided; cost and security weight. |
| 4 | Email sign-up | Custom SMTP · disable confirmation · social sign-in only | Social sign-in now; SMTP when a domain exists. |
| 5 | Licensing and attribution | Review terms of upstream material before any publication | Do before public hosting. |
| 6 | Tutor provider | Gemini free tier · paid tier (no training on data) · OpenAI with credit · Claude | Paid tier before onboarding real learners, for privacy. |
| 7 | Admin scope | Owner-only dashboard · cohort leads · full roles | Owner-only first. |

## 19. Appendices

### A. Tracks and project counts

| Track | Projects | Track | Projects |
|---|---|---|---|
| 01 Imperative Go | 7 | 09 Artificial Intelligence | 22 |
| 02 Architecture Rust | 6 | 10 Video Games | 11 |
| 03 Full Stack JS | 6 | 11 Mobile and Applications | 10 |
| 04 Algorithm | 4 | 12 Cybersecurity | 20 |
| 05 AdminSys | 6 | 13 Blockchain and Crypto | 4 |
| 06 Inner Ring (Imperative Algorithm) | 5 | 14 Cloud and DevOps | 15 |
| 07 Architecture Outer Branch | 4 | 15 Java | 11 |
| 08 Full Stack Side Branch | 4 | **Total** | **135** |

### B. Piscines

| Piscine | Exercises | Quests | Exam bank | Raids |
|---|---|---|---|---|
| Go | 134 | 8 | 186 | 3 |
| JavaScript | 115 | 9 | 28 | 5 |
| Rust | 102 | 5 | 44 | 3 |
| Legacy Beginner | 98 | 9 | 0 | 3 |
| DevOps | 65 | 6 | 6 | 1 |
| Java | 64 | 6 | 45 | 3 |
| Blockchain | 44 | 6 | 0 | 0 |
| AI.GO | 22 | 4 | 0 | 1 |
| Flutter | 22 | 4 | 0 | 0 |
| AI | 21 | 5 | 0 | 0 |
| UX | 7 | 4 | 0 | 0 |
| UI | 5 | 3 | 0 | 0 |
| **Total** | **699** |  |  |  |

### C. The 14 graduate competencies (verbatim from the overview)

Computational thinking · multi-paradigm programming · algorithm design · memory, processes, networking and OS concepts · maintainable architecture · backend APIs · interactive frontend systems · databases · testing · secure engineering · DevOps · Git and collaboration · effective AI tooling and specialization · independent research and delivery.

### D. Platform history

| Pull requests | Delivered |
|---|---|
| #26–#27 | Interactive Galaxy; progress dashboard |
| #28–#30 | Knowledge library; guide-detection fix (94 pages); competency engine; portfolio |
| #31 | Peer audits; v1.0 tagged |
| #32 | Accounts and cross-device sync (Supabase) |
| #33 | Coding workspace with official tests; AI tutor (Gemini) with solution guard |
| #34 | GitHub integration; sign in with GitHub and Google; save solutions to GitHub |

### E. Glossary

| Term | Meaning |
|---|---|
| Piscine | An intensive foundation programme of short exercises grouped into quests, with exam banks and group raids. |
| Track | A branch of multi-week engineering projects, each with an audit. |
| Audit | The checklist a peer uses to verify a project. |
| Galaxy | 01Edu's visual map of branches and projects. |
| Reconstructed | Placement or ordering inferred by this project, not confirmed by an official source. |
| RLS | Row-level security: database rules that restrict each user to their own rows. |
