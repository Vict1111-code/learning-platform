// Shared progress and competency logic. The dashboard writes ticks; the competencies and
// portfolio pages read them through this module, so both compute levels the same way.

export const PROGRESS_KEY = 'galaxy-progress-v1';

export function loadDone() {
  try { return JSON.parse(localStorage.getItem(PROGRESS_KEY) || '{}') || {}; } catch (e) { return {}; }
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
