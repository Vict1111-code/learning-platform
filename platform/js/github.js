// Public facts about the GitHub repositories learners link: does it exist, its latest commit on
// the default branch, and its languages. Uses GitHub's REST API without signing in, so only
// public repositories can be read and GitHub allows 60 requests an hour per network address.
// One check costs three requests, so results are cached in this browser.

const CACHE_KEY = 'galaxy-github-cache-v1';
const TTL = 60 * 60 * 1000;          // reuse a check for an hour unless the learner asks again
let blockedUntil = 0;                // set when GitHub says the hourly allowance is used up

export function parseRepo(url) {
  let u;
  try { u = new URL(String(url || '').trim()); } catch (e) { return null; }
  if (u.protocol !== 'https:' && u.protocol !== 'http:') return null;
  if (!/^(www\.)?github\.com$/i.test(u.hostname)) return null;
  const [owner, raw] = u.pathname.split('/').filter(Boolean);
  const repo = (raw || '').replace(/\.git$/i, '');
  if (!/^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$/.test(owner || '') || !/^[A-Za-z0-9._-]{1,100}$/.test(repo)) return null;
  return { owner, repo };
}

const loadCache = () => { try { const c = JSON.parse(localStorage.getItem(CACHE_KEY) || '{}'); return c && typeof c === 'object' ? c : {}; } catch (e) { return {}; } };
function saveCache(c) {
  // Keep the cache small: the 50 most recent checks.
  const keep = Object.entries(c).sort((a, b) => (b[1].checked || 0) - (a[1].checked || 0)).slice(0, 50);
  try { localStorage.setItem(CACHE_KEY, JSON.stringify(Object.fromEntries(keep))); } catch (e) { /* full: skip caching */ }
}

const fail = (code, message) => Object.assign(new Error(message), { code });
const clock = ms => new Date(ms).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

async function api(path) {
  if (Date.now() < blockedUntil) throw fail('rate', `GitHub's hourly limit for unsigned requests is used up. Try again after ${clock(blockedUntil)}.`);
  let r;
  try { r = await fetch('https://api.github.com' + path, { headers: { Accept: 'application/vnd.github+json' } }); }
  catch (e) { throw fail('network', 'Could not reach GitHub.'); }
  if ((r.status === 403 || r.status === 429) && r.headers.get('x-ratelimit-remaining') === '0') {
    blockedUntil = Number(r.headers.get('x-ratelimit-reset')) * 1000 || Date.now() + 15 * 60 * 1000;
    throw fail('rate', `GitHub's hourly limit for unsigned requests is used up. Try again after ${clock(blockedUntil)}.`);
  }
  if (r.status === 404) throw fail('missing', 'Not found on GitHub: the repository does not exist or is private.');
  if (r.status === 409) throw fail('empty', 'The repository is empty.');
  if (!r.ok) throw fail('http', `GitHub answered ${r.status}.`);
  return r.json();
}

const str = (v, n = 200) => (typeof v === 'string' ? v.slice(0, n) : '');

// Returns { full, url, branch, pushed, archived, fork, description, languages: [[name, pct]], head: { sha, date, message } | null, checked }
// or throws an Error with .code in rate | missing | empty | network | http. Returns null for a non-GitHub URL.
export async function repoInfo(url, { fresh = false } = {}) {
  const id = parseRepo(url);
  if (!id) return null;
  const key = `${id.owner}/${id.repo}`.toLowerCase();
  const cache = loadCache();
  if (!fresh && cache[key] && Date.now() - cache[key].checked < TTL) return cache[key];

  const meta = await api(`/repos/${id.owner}/${id.repo}`);
  const branch = str(meta.default_branch, 100) || 'main';
  let head = null;
  try {
    const commits = await api(`/repos/${id.owner}/${id.repo}/commits?per_page=1&sha=${encodeURIComponent(branch)}`);
    const c = Array.isArray(commits) && commits[0];
    if (c && /^[0-9a-f]{40}$/.test(c.sha)) {
      head = { sha: c.sha, date: str(c.commit?.committer?.date || c.commit?.author?.date, 40),
               message: str((c.commit?.message || '').split('\n')[0], 120) };
    }
  } catch (e) { if (e.code !== 'empty') throw e; }
  let languages = [];
  try {
    const l = await api(`/repos/${id.owner}/${id.repo}/languages`);
    const total = Object.values(l).reduce((a, b) => a + (Number(b) || 0), 0);
    if (total) languages = Object.entries(l).filter(([, b]) => Number(b) > 0)
      .sort((a, b) => b[1] - a[1]).slice(0, 4).map(([name, b]) => [str(name, 40), Math.round(100 * b / total)]);
  } catch (e) { if (e.code === 'rate') throw e; }
  const htmlUrl = str(meta.html_url, 300);
  const info = {
    full: str(meta.full_name, 140) || key,
    url: /^https:\/\/github\.com\//.test(htmlUrl) ? htmlUrl : `https://github.com/${id.owner}/${id.repo}`,
    branch, pushed: str(meta.pushed_at, 40), archived: !!meta.archived, fork: !!meta.fork,
    description: str(meta.description, 200), languages, head, checked: Date.now(),
  };
  const c2 = loadCache(); c2[key] = info; saveCache(c2);
  return info;
}

export const shortSha = sha => String(sha || '').slice(0, 7);
export const day = iso => String(iso || '').slice(0, 10);
export const languageLine = info => (info.languages || []).map(([n, p]) => `${n} ${p}%`).join(' · ');
// A commit SHA as people type it: 7 to 40 hex characters.
export const isSha = s => /^[0-9a-f]{7,40}$/i.test(String(s || '').trim());
export const commitUrl = (url, sha) => {
  const id = parseRepo(url);
  return id && isSha(sha) ? `https://github.com/${id.owner}/${id.repo}/commit/${String(sha).trim().toLowerCase()}` : '';
};
