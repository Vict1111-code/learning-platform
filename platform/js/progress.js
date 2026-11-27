// Shared progress and competency logic. The dashboard writes ticks; the competencies and
// portfolio pages read them through this module, so both compute levels the same way.

// Learners no longer tick items done: completion comes from evidence the platform recorded.
//   Exercise with official tests: every official test passed in the workspace.
//   Exercise without tests: the checklist confirmed AND the solution saved to the learner's GitHub.
//   Track project: a platform-verified audit ("Audit me", recorded on the server). Peer reviews
//   exchanged as files cannot be verified, so they are shown but do not complete a project.
// The old manual ticks are kept, read-only, as "self-marked"; they no longer count.
export const PROGRESS_KEY = 'galaxy-progress-v1';
export const WORKSPACE_KEY = 'galaxy-workspace-v1';
// Copy of the learner's server-recorded "Audit me" results (see js/verified.js).
export const VERIFIED_KEY = 'galaxy-verified-v1';
const readKey = k => { try { const v = JSON.parse(localStorage.getItem(k) || 'null'); return v && typeof v === 'object' && !Array.isArray(v) ? v : null; } catch (e) { return null; } };

export function loadSelfMarked() { return readKey(PROGRESS_KEY) || {}; }

// { path: { kind: 'tests' | 'checklist' | 'audit', at } } for everything with evidence.
export function loadEvidence() {
  const out = {};
  const ws = readKey(WORKSPACE_KEY) || {};
  const passed = ws.passed && typeof ws.passed === 'object' ? ws.passed : {};
  for (const [p, at] of Object.entries(passed)) if (typeof at === 'string') out[p] = { kind: 'tests', at };
  const checks = ws.checks && typeof ws.checks === 'object' ? ws.checks : {};
  const pushed = ws.gh && ws.gh.pushed && typeof ws.gh.pushed === 'object' ? ws.gh.pushed : {};
  for (const [p, c] of Object.entries(checks)) {
    if (!out[p] && c && c.mode === 'none' && typeof c.at === 'string' && pushed[p] && pushed[p].blob) {
      out[p] = { kind: 'checklist', at: c.at > pushed[p].at ? c.at : pushed[p].at };
    }
  }
  const v = readKey(VERIFIED_KEY);
  const sess = readKey('galaxy-session-v1');
  if (v && Array.isArray(v.rows) && sess && v.user === sess.id) {
    for (const r of v.rows) {
      if (r && r.verdict === 'verified' && typeof r.project === 'string' && !out[r.project]) out[r.project] = { kind: 'audit', at: String(r.created_at) };
    }
  }
  return out;
}

// The map every page uses: path -> true when the item is complete with evidence.
export function loadDone() {
  return Object.fromEntries(Object.keys(loadEvidence()).map(p => [p, true]));
}

export const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
// Statement paths are repository-relative; pages live in platform/, so step up one level.
export const href = p => '../' + p.split('/').map(encodeURIComponent).join('/');
export const isProject = it => !it.unit.startsWith('piscine-');
export const unitLabel = it => isProject(it) ? it.ctx : it.ctx.split(' · ')[0];

export async function loadData(names) {
  return Promise.all(names.map(f => fetch(`./data/${f}.json`).then(r => {
    if (!r.ok) throw new Error(`data/${f}.json: HTTP ${r.status}`);
    return r.json();
  })));
}

// Level of one competency from the ticked items, using the thresholds in competencies.json.
export function assess(spec, lib, c, done) {
  const t = spec.level_thresholds;
  const items = c.items.map(([n, why]) => ({ it: lib.items[n], why }));
  const fin = items.filter(x => done[x.it.p]);
  const projDone = fin.filter(x => isProject(x.it)).length;
  const practised = fin.length >= t.practised_min_items || fin.length >= t.practised_min_fraction * items.length;
  const level = !fin.length ? 'not-started'
    : practised && projDone >= t.demonstrated_min_projects ? 'demonstrated'
    : practised ? 'practised' : 'developing';
  // Items are already in the recommended order, so the first unfinished one is the next step.
  const next = items.find(x => !done[x.it.p]);
  const nextProj = items.find(x => isProject(x.it) && !done[x.it.p]);
  return { items, fin: fin.length, projDone, projects: c.projects, level, next, nextProj };
}

export const levelLabels = spec => Object.fromEntries(spec.levels.map(l => [l.id, l.label]));

// Peer audits. Reviews live in this browser only. Each one records the audit version it was
// made against, so a review is flagged when the audit file changes after it.
export const AUDIT_KEY = 'galaxy-audits-v1';
// received: a peer audited my project · self: I checked my own project · given: I audited someone else.
export const REVIEW_KINDS = {
  received: 'Peer audit of my project',
  self: 'Self-check of my project',
  given: 'I audited another learner',
};

export function loadAuditStore() {
  let s;
  try { s = JSON.parse(localStorage.getItem(AUDIT_KEY) || '{}'); } catch (e) { s = {}; }
  if (!s || typeof s !== 'object' || Array.isArray(s)) s = {};
  s.reviews = Array.isArray(s.reviews) ? s.reviews.filter(r => r && typeof r === 'object' && typeof r.p === 'string') : [];
  if (!s.drafts || typeof s.drafts !== 'object' || Array.isArray(s.drafts)) s.drafts = {};
  return s;
}

export function saveAuditStore(s) {
  try { localStorage.setItem(AUDIT_KEY, JSON.stringify(s)); return true; } catch (e) { return false; }
}

// Every answerable check of a project, in order. Ids are positional: s<section>q<question>, or
// s<section>x for the one check the platform adds to a section that states criteria only as text.
export function auditChecks(project) {
  const out = [];
  project.sections.forEach((s, si) => {
    s.q.forEach((q, qi) => out.push({ id: `s${si}q${qi}`, bonus: !!q.b, added: false }));
    if (s.x) out.push({ id: `s${si}x`, bonus: s.x === 2, added: true });
  });
  return out;
}

// Pass when every required check is Yes; incomplete while any required check is unanswered.
export function auditVerdict(project, answers) {
  const checks = auditChecks(project);
  const req = checks.filter(c => !c.bonus), bon = checks.filter(c => c.bonus);
  const yes = req.filter(c => answers[c.id] === 'y').length;
  const no = req.filter(c => answers[c.id] === 'n').length;
  const status = no ? 'fail' : yes === req.length ? 'pass' : 'incomplete';
  return { status, required: req.length, yes, no, open: req.length - yes - no,
           bonus: bon.length, bonusYes: bon.filter(c => answers[c.id] === 'y').length };
}

// The review that best evidences a project of mine: a passed peer audit, newest first.
// Self-checks never count as evidence; they are reported separately.
export function auditEvidence(reviews, path) {
  const mine = reviews.filter(r => r.p === path && r.kind !== 'given' && r.verdict)
    .sort((a, b) => String(b.date).localeCompare(String(a.date)));
  return {
    peer: mine.find(r => r.kind === 'received' && r.verdict.status === 'pass') || null,
    self: mine.find(r => r.kind === 'self') || null,
  };
}
