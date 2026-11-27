// The recommended learning path and what the learner has done on it, shared by Home, Dashboard
// and Curriculum so they always agree. Also the learner's recent activity, built only from what
// the platform has recorded (tests passed, solutions saved to GitHub, audits), never invented.
import { loadAuditStore } from './progress.js';

export async function loadPath() {
  const get = f => fetch(`./data/${f}.json`).then(r => { if (!r.ok) throw new Error(`data/${f}.json: HTTP ${r.status}`); return r.json(); });
  const [idx, lp, ws] = await Promise.all([get('curriculum-index'), get('learning-path'), get('workspace').catch(() => null)]);
  return buildPath(idx, lp, ws);
}

// A step's trackable items: a Piscine's exercises or a track's projects (reference documents excluded).
function itemsFor(idx, kind, path) {
  const name = String(path || '').split('/').pop();
  if (kind === 'piscine') {
    const p = idx.piscines.find(x => 'piscine-' + x.slug === name);
    return p ? p.quests.flatMap(q => q.exercises.map(e => ({ n: e.name, p: e.path, grp: q.title, unit: p.label }))) : [];
  }
  const t = idx.tracks.find(x => x.slug === name);
  return t ? t.projects.filter(pr => !pr.reference).map(pr => ({ n: pr.name, p: pr.path, grp: null, unit: t.label })) : [];
}

export function buildPath(idx, lp, ws) {
  const core = lp.core_sequence.map(s => s.kind === 'unmapped'
    ? { ...s, unmapped: true, items: [], required: false }
    : { ...s, items: itemsFor(idx, s.kind, s.path), required: !s.optional });
  const specs = lp.specialisation_stage.specialisations.map(sp => ({
    id: sp.id, label: sp.label, kind: 'specialisation', required: false, hasPiscine: !!sp.piscine,
    items: (sp.piscine ? itemsFor(idx, 'piscine', sp.piscine) : []).concat(itemsFor(idx, 'track', sp.track)),
  }));
  const testable = new Map(ws ? ws.exercises.map(e => [e.p, e]) : []);
  return { idx, lp, core, specs, testable };
}

// A step "passes" (and unlocks what follows) at this share of its items completed with evidence.
export const UNLOCK_SHARE = 0.8;
const passes = (c, n) => n > 0 && c >= Math.ceil(UNLOCK_SHARE * n);

export function stepState(step, done) {
  const n = step.items.length, c = step.items.filter(i => done[i.p]).length;
  return { c, n, need: Math.ceil(UNLOCK_SHARE * n), passed: passes(c, n),
           status: !n ? 'empty' : c === n ? 'done' : passes(c, n) ? 'passed' : c > 0 ? 'active' : 'todo' };
}

// Which steps are open. Core steps open in order: a step is open once every earlier required step
// has passed. Optional steps never block. Specialisations open once every required core step has passed.
export function locks(path, done) {
  const out = new Map();
  let blocker = null;
  for (const s of path.core) {
    if (s.unmapped) continue;
    out.set(s, blocker ? { locked: true, by: blocker } : { locked: false });
    if (s.required && !blocker && !stepState(s, done).passed) blocker = s;
  }
  for (const s of path.specs) out.set(s, blocker ? { locked: true, by: blocker } : { locked: false });
  return out;
}
export const stepOf = (path, p) => [...path.core, ...path.specs].find(s => s.items.some(i => i.p === p)) || null;
// Null when the item can be worked on; otherwise { step, by } naming the step that must pass first.
export function itemLock(path, done, p) {
  const step = stepOf(path, p);
  if (!step) return null;
  const l = locks(path, done).get(step);
  return l && l.locked ? { step, by: l.by } : null;
}

// The next thing to do: the first unfinished item of the first required step that has not passed,
// then anything unfinished in an open step.
export function nextUp(path, done) {
  const open = locks(path, done);
  const req = path.core.filter(s => s.required);
  const firstNotPassed = req.find(s => !stepState(s, done).passed);
  const order = [firstNotPassed, ...req, ...path.core.filter(s => !s.required && !s.unmapped), ...path.specs].filter(Boolean);
  for (const step of order) {
    if (open.get(step)?.locked) continue;
    const item = step.items.find(i => !done[i.p]);
    if (item) return { step, item };
  }
  return null;
}

// Where the learner is on the Home illustration.
export function stage(path, done) {
  if (!Object.keys(done).length) return 'start';
  const nx = nextUp(path, done);
  if (!nx) return 'portfolio';
  if (path.specs.includes(nx.step)) return 'spec';
  return nx.step.kind === 'piscine' ? 'piscines' : 'core';
}

// Overall progress on the required line.
export function requiredProgress(path, done) {
  let c = 0, n = 0;
  for (const s of path.core) if (s.required) { const st = stepState(s, done); c += st.c; n += st.n; }
  return { c, n, pct: n ? Math.round(100 * c / n) : 0 };
}

// Exercises open in the Workspace, track projects on their project page.
export const itemHref = (path, p) => path.testable.has(p) ? `./workspace.html?p=${encodeURIComponent(p)}`
  : /^curriculum\/(?!00-Piscines\/)/.test(p) ? `./project.html?p=${encodeURIComponent(p)}` : '../' + p.split('/').map(encodeURIComponent).join('/');
const nameOf = p => String(p || '').split('/').slice(-2, -1)[0] || p;

// ---- Recent activity ----
function readJson(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }

export function recentActivity(limit = 8) {
  const ev = [];
  const ws = readJson('galaxy-workspace-v1') || {};
  for (const [p, at] of Object.entries(ws.passed || {})) {
    if (typeof at === 'string') ev.push({ at, kind: 'ok', text: `Passed all official tests · ${nameOf(p)}`, href: `./workspace.html?p=${encodeURIComponent(p)}` });
  }
  for (const [p, c] of Object.entries(ws.checks || {})) {
    if (c && typeof c.at === 'string') ev.push({ at: c.at, kind: 'ok', text: `Checklist confirmed · ${nameOf(p)}`, href: `./workspace.html?p=${encodeURIComponent(p)}` });
  }
  for (const [p, r] of Object.entries((ws.gh && ws.gh.pushed) || {})) {
    if (r && typeof r.at === 'string') ev.push({ at: r.at, kind: 'gh', text: `Saved to GitHub · ${nameOf(p)}`, href: typeof r.url === 'string' && /^https:\/\/github\.com\//.test(r.url) ? r.url : '' });
  }
  for (const r of loadAuditStore().reviews) {
    if (typeof r.date !== 'string' || !r.verdict) continue;
    const st = r.verdict.status === 'pass' ? 'passed' : r.verdict.status === 'fail' ? 'failed' : 'incomplete';
    const text = r.kind === 'given' ? `Audited ${r.learner || 'a learner'}'s ${nameOf(r.p)} (${st})`
      : r.kind === 'self' ? `Self-checked ${nameOf(r.p)} (${st})` : `Peer audit of ${nameOf(r.p)} ${st}`;
    ev.push({ at: r.date, kind: r.verdict.status === 'pass' ? 'ok' : 'audit', text, href: `./audits.html?p=${encodeURIComponent(r.p)}` });
  }
  return ev.filter(e => !isNaN(Date.parse(e.at))).sort((a, b) => b.at.localeCompare(a.at)).slice(0, limit);
}

export function timeAgo(iso) {
  const s = (Date.now() - Date.parse(iso)) / 1000;
  if (s < 60) return 'just now';
  if (s < 3600) return `${Math.floor(s / 60)} min ago`;
  if (s < 86400) return `${Math.floor(s / 3600)} h ago`;
  if (s < 172800) return 'yesterday';
  if (s < 30 * 86400) return `${Math.floor(s / 86400)} days ago`;
  return String(iso).slice(0, 10);
}

// Skill-gap recommendations ("adaptive learning"): for the competencies with the smallest share of
// their mapped work completed, the next item the learner can open now (not locked, not done), in
// the recommended order. rows: [{ c: competency, a: assess(...) }]. Returns up to n suggestions.
export function skillGaps(path, done, rows, n = 3) {
  // Position on the path, required steps first, so ties favour the main line over optional warm-ups.
  const order = new Map(); let k = 0;
  for (const st of [...path.core.filter(x => x.required), ...path.core.filter(x => !x.required), ...path.specs]) for (const it of st.items) if (!order.has(it.p)) order.set(it.p, k++);
  const rank = p => (order.has(p) ? order.get(p) : 1e9);
  const out = [], seen = new Set();
  const cands = rows.filter(r => r.a.items.length).map(r => {
    const open = r.a.items.filter(x => !done[x.it.p] && !itemLock(path, done, x.it.p));
    return { ...r, share: r.a.fin / r.a.items.length, open: open.sort((x, y) => rank(x.it.p) - rank(y.it.p)) };
  }).filter(r => r.open.length)
    .sort((x, y) => x.share - y.share || rank(x.open[0].it.p) - rank(y.open[0].it.p));
  for (const r of cands) {
    const pick = r.open.find(x => !seen.has(x.it.p));
    if (!pick) continue;
    seen.add(pick.it.p);
    out.push({ c: r.c, a: r.a, share: r.share, item: pick.it, why: pick.why });
    if (out.length >= n) break;
  }
  return out;
}
