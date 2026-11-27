// The learner's "Audit me" results. They live in public.project_audits, written only by the audit
// Edge Function; this module reads them (each learner sees only their own rows) and keeps a copy
// in this browser so every page can count verified projects without waiting for the network.
import { BACKEND } from './backend.js';
import { session, accessToken } from './sync.js';
import { ghAuth } from './github.js';
import { VERIFIED_KEY } from './progress.js';

export async function refreshVerified() {
  if (!BACKEND.url || !session()) return null;
  const r = await fetch(`${BACKEND.url}/rest/v1/project_audits?select=id,project,audit_version,repo,commit_sha,verdict,summary,checks,review,model,created_at&order=created_at.desc&limit=500`,
    { headers: { apikey: BACKEND.key, Authorization: `Bearer ${await accessToken()}` } });
  if (!r.ok) throw new Error(`Could not load your audits (HTTP ${r.status}).`);
  const rows = await r.json();
  const before = localStorage.getItem(VERIFIED_KEY);
  const now = JSON.stringify({ user: session().id, rows });
  try { localStorage.setItem(VERIFIED_KEY, now); } catch (e) { /* storage full */ }
  if (before !== now) document.dispatchEvent(new CustomEvent('galaxy-verified', { detail: rows }));
  return rows;
}

// Ask the server to audit a project. Resolves with the recorded result, or throws with its message.
export async function auditMe({ project, version, sections, repo, commit, answers }) {
  const tok = ghAuth();
  const r = await fetch(`${BACKEND.url}/functions/v1/audit`, {
    method: 'POST',
    headers: { apikey: BACKEND.key, Authorization: `Bearer ${await accessToken()}`, 'Content-Type': 'application/json' },
    // The GitHub token (if connected) lets the server read a private repository for this one request.
    body: JSON.stringify({ project, version, sections, repo, commit, answers, gh_token: tok ? tok.token : '' }),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || `The audit could not run (HTTP ${r.status}).`);
  await refreshVerified().catch(() => {});
  return j;
}
