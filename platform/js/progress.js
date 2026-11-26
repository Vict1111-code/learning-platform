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
