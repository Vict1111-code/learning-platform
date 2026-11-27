// GitHub for the platform.
//
// Reading: public facts about a linked repository (does it exist, its latest commit on the default
// branch, its languages). Works without signing in, within GitHub's 60 requests an hour.
//
// Writing: once a learner signs in with GitHub (account.html), Supabase hands the browser a GitHub
// token. With it this module creates repositories in the learner's account and writes files to
// them. The token stays in this browser (localStorage, galaxy-github-token-v1): it is never synced
// to the platform's database and never sent anywhere except api.github.com.
import { BACKEND } from './backend.js';

const API = String(BACKEND.githubApi || 'https://api.github.com').replace(/\/$/, '');
const CACHE_KEY = 'galaxy-github-cache-v1';
const TOKEN_KEY = 'galaxy-github-token-v1';
const TTL = 60 * 60 * 1000;          // reuse a check for an hour unless the learner asks again
let blockedUntil = 0;                // set when GitHub says the hourly allowance is used up

// ---- The learner's GitHub connection ----
export function ghAuth() {
  try {
    const t = JSON.parse(localStorage.getItem(TOKEN_KEY) || 'null');
    return t && typeof t.token === 'string' && t.token ? t : null;
  } catch (e) { return null; }
}
export function setGhAuth(token) { localStorage.setItem(TOKEN_KEY, JSON.stringify({ token, at: Date.now() })); }
export function clearGhAuth() { localStorage.removeItem(TOKEN_KEY); }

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
export const validRepoName = n => /^[A-Za-z0-9._-]{1,100}$/.test(String(n || '')) && !/^\.+$/.test(n);

const loadCache = () => { try { const c = JSON.parse(localStorage.getItem(CACHE_KEY) || '{}'); return c && typeof c === 'object' ? c : {}; } catch (e) { return {}; } };
function saveCache(c) {
  const keep = Object.entries(c).sort((a, b) => (b[1].checked || 0) - (a[1].checked || 0)).slice(0, 50);
  try { localStorage.setItem(CACHE_KEY, JSON.stringify(Object.fromEntries(keep))); } catch (e) { /* full: skip caching */ }
}

const fail = (code, message) => Object.assign(new Error(message), { code });
const clock = ms => new Date(ms).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

// One GitHub API call. Signed-in learners send their token, which also lifts the hourly limit.
async function request(path, { method = 'GET', body, auth = true } = {}) {
  if (Date.now() < blockedUntil) throw fail('rate', `GitHub's hourly request limit is used up. Try again after ${clock(blockedUntil)}.`);
  const tok = auth ? ghAuth() : null;
  const headers = { Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28' };
  if (tok) headers.Authorization = `Bearer ${tok.token}`;
  if (body !== undefined) headers['Content-Type'] = 'application/json';
  let r;
  try { r = await fetch(API + path, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) }); }
  catch (e) { throw fail('network', 'Could not reach GitHub.'); }
  if (r.status === 401 && tok) {
    clearGhAuth();
    throw fail('auth', 'Your GitHub connection has expired or was revoked. Connect GitHub again on the Account page.');
  }
  if ((r.status === 403 || r.status === 429) && r.headers.get('x-ratelimit-remaining') === '0') {
    blockedUntil = Number(r.headers.get('x-ratelimit-reset')) * 1000 || Date.now() + 15 * 60 * 1000;
    throw fail('rate', `GitHub's hourly request limit is used up. Try again after ${clock(blockedUntil)}.`);
  }
  if (r.status === 404) throw fail('missing', 'Not found on GitHub: the repository does not exist or is private.');
  if (r.status === 409) throw fail('empty', 'The repository is empty.');
  let data = null;
  try { data = r.status === 204 ? null : await r.json(); } catch (e) { /* no body */ }
  if (r.status === 403) throw fail('forbidden', (data && data.message) ? `GitHub refused: ${data.message}` : 'GitHub refused the request.');
  if (r.status === 422) {
    const detail = data && Array.isArray(data.errors) && data.errors[0] && (data.errors[0].message || data.errors[0].code);
    throw fail('invalid', `GitHub could not do that${detail ? `: ${detail}` : ''}.`);
  }
  if (!r.ok) throw fail('http', `GitHub answered ${r.status}.`);
  return { data, headers: r.headers };
}
const api = async (path, opts) => (await request(path, opts)).data;
const str = (v, n = 200) => (typeof v === 'string' ? v.slice(0, n) : '');

// ---- Reading a repository ----
// Returns { full, url, branch, pushed, archived, fork, private, description, languages: [[name, pct]],
// head: { sha, date, message } | null, checked }, or throws an Error with .code. Null for a non-GitHub URL.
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
    const total = Object.values(l || {}).reduce((a, b) => a + (Number(b) || 0), 0);
    if (total) languages = Object.entries(l).filter(([, b]) => Number(b) > 0)
      .sort((a, b) => b[1] - a[1]).slice(0, 4).map(([name, b]) => [str(name, 40), Math.round(100 * b / total)]);
  } catch (e) { if (e.code === 'rate' || e.code === 'auth') throw e; }
  const htmlUrl = str(meta.html_url, 300);
  const info = {
    full: str(meta.full_name, 140) || key,
    url: /^https:\/\/github\.com\//.test(htmlUrl) ? htmlUrl : `https://github.com/${id.owner}/${id.repo}`,
    branch, pushed: str(meta.pushed_at, 40), archived: !!meta.archived, fork: !!meta.fork, private: !!meta.private,
    description: str(meta.description, 200), languages, head, checked: Date.now(),
  };
  const c2 = loadCache(); c2[key] = info; saveCache(c2);
  return info;
}

// ---- Writing, for a learner who connected GitHub ----
// The connected account: { login, url, scopes: [...] }. Cached for the page's lifetime.
let me = null;
export async function ghMe({ fresh = false } = {}) {
  if (!ghAuth()) throw fail('auth', 'Connect GitHub on the Account page first.');
  if (me && !fresh) return me;
  const { data, headers } = await request('/user');
  me = { login: str(data.login, 39), url: str(data.html_url, 200),
         scopes: (headers.get('x-oauth-scopes') || '').split(',').map(s => s.trim()).filter(Boolean) };
  return me;
}
export function forgetMe() { me = null; }

const shape = r => ({ owner: str(r.owner?.login, 39), name: str(r.name, 100), full: str(r.full_name, 140),
  url: str(r.html_url, 300), private: !!r.private, branch: str(r.default_branch, 100) || 'main' });

// Find the learner's repository with this name, or create it (with a README so it has a branch).
export async function ensureRepo(name, { priv = true, description = '', readme = '' } = {}) {
  if (!validRepoName(name)) throw fail('invalid', 'Repository names use letters, digits, ".", "-" and "_".');
  const { login } = await ghMe();
  try { return { ...shape(await api(`/repos/${login}/${encodeURIComponent(name)}`)), created: false }; }
  catch (e) { if (e.code !== 'missing') throw e; }
  const repo = { ...shape(await api('/user/repos', { method: 'POST',
    body: { name, private: !!priv, description: str(description, 300), auto_init: true } })), created: true };
  if (readme) {
    try { await putFile(repo, 'README.md', readme, 'Describe this repository', { retry: true }); } catch (e) { /* the repo still works */ }
  }
  return repo;
}

// The learner's repository with this name, or null if it does not exist (never creates one).
export async function findRepo(name) {
  if (!validRepoName(name)) return null;
  const { login } = await ghMe();
  try { return shape(await api(`/repos/${login}/${encodeURIComponent(name)}`)); }
  catch (e) { if (e.code === 'missing') return null; throw e; }
}

// Read one text file from the default branch: { text, sha, url }, or null if it is not there.
export async function getFile(repo, path) {
  const enc = path.split('/').map(encodeURIComponent).join('/');
  let f;
  try { f = await api(`/repos/${repo.owner}/${encodeURIComponent(repo.name)}/contents/${enc}?ref=${encodeURIComponent(repo.branch)}`); }
  catch (e) { if (e.code === 'missing' || e.code === 'empty') return null; throw e; }
  if (!f || Array.isArray(f) || f.type !== 'file') throw fail('invalid', `"${path}" is not a file in the repository.`);
  if (f.encoding !== 'base64' || typeof f.content !== 'string') throw fail('invalid', `"${path}" is too large to load here (over 1 MB).`);
  const bin = atob(f.content.replace(/\s/g, ''));
  const bytes = Uint8Array.from(bin, c => c.charCodeAt(0));
  let text;
  try { text = new TextDecoder('utf-8', { fatal: true }).decode(bytes); }
  catch (e) { throw fail('invalid', `"${path}" is not a text file.`); }
  return { text, sha: str(f.sha, 40), url: str(f.html_url, 300) };
}

function base64(text) {
  const bytes = new TextEncoder().encode(text);
  let bin = '';
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}
// Git's id for file content, so an unchanged file is not committed again.
export async function gitBlobSha(text) {
  const body = new TextEncoder().encode(text);
  const head = new TextEncoder().encode(`blob ${body.length}\0`);
  const all = new Uint8Array(head.length + body.length);
  all.set(head); all.set(body, head.length);
  const d = await crypto.subtle.digest('SHA-1', all);
  return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join('');
}

// Write one text file. Returns { unchanged, commit, blob, url }.
export async function putFile(repo, path, text, message, { retry = false } = {}) {
  const enc = path.split('/').map(encodeURIComponent).join('/');
  const base = `/repos/${repo.owner}/${encodeURIComponent(repo.name)}/contents/${enc}`;
  const blob = await gitBlobSha(text);
  const fileUrl = `${repo.url}/blob/${encodeURIComponent(repo.branch)}/${enc}`;
  for (let attempt = 0; ; attempt++) {
    try {
      let sha = null;
      try {
        const f = await api(`${base}?ref=${encodeURIComponent(repo.branch)}`);
        if (Array.isArray(f)) throw fail('invalid', `"${path}" is a folder in the repository.`);
        sha = f.sha;
      } catch (e) { if (e.code !== 'missing' && e.code !== 'empty') throw e; }
      if (sha === blob) return { unchanged: true, blob, url: fileUrl };
      const r = await api(base, { method: 'PUT', body: { message: str(message, 200), content: base64(text),
        branch: repo.branch, ...(sha ? { sha } : {}) } });
      return { unchanged: false, commit: str(r?.commit?.sha, 40), blob: str(r?.content?.sha, 40) || blob,
               url: str(r?.content?.html_url, 300) || fileUrl };
    } catch (e) {
      // A repository created a moment ago can briefly answer 404/409; try once more.
      if (retry && attempt === 0 && (e.code === 'missing' || e.code === 'empty')) { await new Promise(s => setTimeout(s, 1500)); continue; }
      throw e;
    }
  }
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
