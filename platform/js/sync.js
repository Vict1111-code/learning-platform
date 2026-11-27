// Account sync. Every page imports this module. When a learner is signed in, it keeps the
// browser stores (dashboard ticks, portfolio, audit reviews) in step with their Supabase row,
// so progress follows them between devices. Signed out, it does nothing and the pages stay
// fully local, exactly as before.
//
// Sync is a three-way merge against the last state both sides agreed on (the "base"): a change
// made on only one side wins, so ticking on one device and unticking on another both survive.
// When the same value changed on both sides, this device wins.
import { BACKEND } from './backend.js';
import { setGhAuth, clearGhAuth, forgetMe } from './github.js';

export const STORES = { progress: 'galaxy-progress-v1', portfolio: 'galaxy-portfolio-v1', audits: 'galaxy-audits-v1',
                         workspace: 'galaxy-workspace-v1' };
const SESSION_KEY = 'galaxy-session-v1';
const BASE_KEY = 'galaxy-sync-base-v1';
const RELOAD_KEY = 'galaxy-sync-reloaded';
export const enabled = !!BACKEND.url;

// ---- Small helpers ----
const readJson = (store, k) => { try { const v = store.getItem(k); return v == null ? undefined : JSON.parse(v); } catch (e) { return undefined; } };
const isObj = v => v !== null && typeof v === 'object' && !Array.isArray(v);
// Key order differs between devices, so compare a canonical form.
function canon(v) {
  if (Array.isArray(v)) return '[' + v.map(canon).join(',') + ']';
  if (isObj(v)) return '{' + Object.keys(v).sort().map(k => JSON.stringify(k) + ':' + canon(v[k])).join(',') + '}';
  return v === undefined ? 'undefined' : JSON.stringify(v);
}
const same = (a, b) => canon(a) === canon(b);

export function merge3(base, local, server) {
  if (same(local, server)) return local;
  if (same(local, base)) return server;
  if (same(server, base)) return local;
  if (isObj(local) && isObj(server)) {
    const out = {}, b = isObj(base) ? base : {};
    for (const k of new Set([...Object.keys(local), ...Object.keys(server)])) {
      const v = merge3(b[k], local[k], server[k]);
      if (v !== undefined) out[k] = v;
    }
    return out;
  }
  return local;
}
// Reviews are a list; merge them as a map keyed by review id so each review merges on its own.
const toMergeable = (key, v) => key === 'audits' && isObj(v) && Array.isArray(v.reviews)
  ? { ...v, reviews: Object.fromEntries(v.reviews.filter(r => r && r.id).map(r => [r.id, r])) } : v;
const fromMergeable = (key, v) => key === 'audits' && isObj(v) && isObj(v.reviews)
  ? { ...v, reviews: Object.values(v.reviews).sort((a, b) => String(a.date).localeCompare(String(b.date))) } : v;

// ---- Auth, over Supabase's REST endpoints (no client library needed) ----
async function call(path, { method = 'POST', body, token, headers = {} } = {}) {
  const r = await fetch(BACKEND.url + path, {
    method,
    headers: { apikey: BACKEND.key, 'Content-Type': 'application/json',
               ...(token ? { Authorization: `Bearer ${token}` } : {}), ...headers },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const text = await r.text();
  let j = null; try { j = text ? JSON.parse(text) : null; } catch (e) { /* not JSON */ }
  if (!r.ok) {
    const e = new Error((j && (j.msg || j.error_description || j.message)) || `HTTP ${r.status}`);
    e.status = r.status; e.code = j && (j.error_code || j.code);
    throw e;
  }
  return j;
}

export const session = () => { const s = readJson(localStorage, SESSION_KEY); return s && s.access && s.refresh ? s : null; };
function keepSession(j) {
  const meta = (j.user && j.user.user_metadata) || {};
  const pic = String(meta.avatar_url || meta.picture || '');
  const s = { access: j.access_token, refresh: j.refresh_token, expires: Math.floor(Date.now() / 1000) + (j.expires_in || 3600),
              email: j.user && j.user.email, id: j.user && j.user.id,
              // Shown in the top bar. Only https pictures from the sign-in provider are kept.
              name: String(meta.full_name || meta.name || meta.user_name || '').slice(0, 80),
              avatar: /^https:\/\//.test(pic) ? pic.slice(0, 500) : '' };
  localStorage.setItem(SESSION_KEY, JSON.stringify(s));
  return s;
}

// Where email links (confirmation, password reset) bring the learner back: the Account page.
const backHere = () => encodeURIComponent(location.origin + location.pathname.replace(/[^/]*$/, 'account.html'));
export async function signUp(email, password) {
  const j = await call(`/auth/v1/signup?redirect_to=${backHere()}`, { body: { email, password } });
  // With email confirmation on, Supabase returns the user but no session until the link is followed.
  if (j && j.access_token) { keepSession(j); return { signedIn: true }; }
  return { signedIn: false };
}
export async function signIn(email, password) {
  keepSession(await call('/auth/v1/token?grant_type=password', { body: { email, password } }));
}
export async function requestPasswordReset(email) {
  await call(`/auth/v1/recover?redirect_to=${backHere()}`, { body: { email } });
}
export async function resendConfirmation(email) {
  await call(`/auth/v1/resend?redirect_to=${backHere()}`, { body: { type: 'signup', email } });
}
export async function updatePassword(password) {
  await call('/auth/v1/user', { method: 'PUT', token: await accessToken(), body: { password } });
}
// Supabase Auth's messages, in plain words. `code` is Supabase's error_code when it sends one.
export function authMessage(e) {
  const m = String((e && e.message) || ''), c = String((e && e.code) || '');
  if (c === 'invalid_credentials' || /invalid login credentials/i.test(m)) return 'That email and password do not match an account. Check them, or reset your password.';
  if (c === 'email_not_confirmed' || /email not confirmed/i.test(m)) return 'Confirm your email first: follow the link we sent you.';
  if (c === 'user_already_exists' || /already registered/i.test(m)) return 'An account with this email already exists. Sign in instead.';
  if (c === 'weak_password' || /password should|weak password/i.test(m)) return 'Choose a stronger password: at least 8 characters, mixing letters, numbers and symbols.';
  if (c === 'same_password' || /different from the old/i.test(m)) return 'Choose a password different from your current one.';
  if (c === 'over_email_send_rate_limit' || c === 'over_request_rate_limit' || (e && e.status === 429) || /rate limit|too many/i.test(m)) return 'Too many attempts. Wait a minute and try again.';
  if (c === 'signup_disabled' || /signups not allowed/i.test(m)) return 'New accounts with email are turned off here. Use GitHub or Google.';
  if (/failed to fetch|networkerror|load failed/i.test(m)) return 'Could not reach the sign-in server. Check your connection.';
  return m || 'Something went wrong. Try again.';
}
export const authCode = e => {
  const m = String((e && e.message) || ''), c = String((e && e.code) || '');
  return c === 'email_not_confirmed' || /email not confirmed/i.test(m) ? 'unconfirmed'
    : c === 'user_already_exists' || /already registered/i.test(m) ? 'exists'
    : c === 'invalid_credentials' || /invalid login credentials/i.test(m) ? 'invalid' : '';
};
// A link to the Account page that brings the learner back here after signing in.
export function signInHref(tab = '') {
  const here = location.pathname.split('/').pop() + location.search;
  const q = new URLSearchParams();
  if (tab) q.set('mode', tab);
  if (/^[a-z-]+\.html/.test(here) && !here.startsWith('account.html')) q.set('next', here);
  return './account.html' + (q.toString() ? '?' + q : '');
}

export async function signOut({ clearLocal = false } = {}) {
  const s = session();
  if (s) { try { await call('/auth/v1/logout', { token: s.access }); } catch (e) { /* already invalid */ } }
  localStorage.removeItem(SESSION_KEY);
  localStorage.removeItem(BASE_KEY);
  clearGhAuth(); forgetMe();
  if (clearLocal) for (const k of Object.values(STORES)) localStorage.removeItem(k);
}
// A valid access token for the signed-in learner, refreshed when close to expiry.
export async function accessToken() {
  let s = session();
  if (!s) throw Object.assign(new Error('not signed in'), { status: 401 });
  if (s.expires - 60 < Date.now() / 1000) {
    try { s = keepSession(await call('/auth/v1/token?grant_type=refresh_token', { body: { refresh_token: s.refresh } })); }
    catch (e) {
      if (e.status >= 400 && e.status < 500) { localStorage.removeItem(SESSION_KEY); localStorage.removeItem(BASE_KEY); }
      throw e;
    }
  }
  return s.access;
}

// ---- Sign in with GitHub or Google ----
// Supabase's provider sends the learner to GitHub or Google, then back to redirect_to with the
// session (and the provider's own token) in the URL fragment. GitHub is asked for the scopes in
// backend.js, so its token can create repositories; Google only identifies the learner.
const OAUTH_KEY = 'galaxy-oauth-provider';
export const PROVIDERS = { github: 'GitHub', google: 'Google' };
export function oauthUrl(provider, back = location.origin + location.pathname) {
  const scopes = provider === 'github' ? `&scopes=${encodeURIComponent(BACKEND.githubScopes || 'repo')}` : '';
  return `${BACKEND.url}/auth/v1/authorize?provider=${encodeURIComponent(provider)}${scopes}`
    + `&redirect_to=${encodeURIComponent(back)}`;
}
// Which of those the project has switched on (Supabase's public auth settings). A disabled provider
// answers with a bare error page, so its button is not shown.
let providersOn = null;
export async function enabledProviders() {
  if (!enabled) return new Set();
  if (!providersOn) {
    providersOn = fetch(`${BACKEND.url}/auth/v1/settings`, { headers: { apikey: BACKEND.key } })
      .then(r => r.ok ? r.json() : {}).then(j => new Set(Object.keys(PROVIDERS).filter(k => j?.external?.[k] === true)))
      .catch(() => new Set());
  }
  return providersOn;
}
export function startOAuth(provider) {
  if (!PROVIDERS[provider]) return;
  try { sessionStorage.setItem(OAUTH_KEY, provider); } catch (e) { /* the token check below still applies */ }
  location.assign(oauthUrl(provider));
}

// Finish a GitHub sign-in when this page is the redirect target. Returns null when it is not,
// { error } when GitHub or Supabase refused, or { ok, github } when signed in.
async function completeOAuthRedirect() {
  const h = new URLSearchParams(location.hash.slice(1));
  const q = new URLSearchParams(location.search);
  const err = h.get('error_description') || q.get('error_description');
  const at = h.get('access_token');
  if (!err && !at) return null;
  // Tokens must not linger in the address bar or in history.
  const clean = new URLSearchParams(q);
  for (const k of ['error', 'error_code', 'error_description']) clean.delete(k);
  history.replaceState(null, '', location.pathname + (clean.toString() ? '?' + clean : ''));
  if (err) return { error: err.replace(/\+/g, ' ') };
  let via = null;
  try { via = sessionStorage.getItem(OAUTH_KEY); sessionStorage.removeItem(OAUTH_KEY); } catch (e) { /* unavailable */ }
  const user = await call('/auth/v1/user', { method: 'GET', token: at });
  keepSession({ access_token: at, refresh_token: h.get('refresh_token'), expires_in: Number(h.get('expires_in')) || 3600, user });
  // Only a GitHub sign-in yields a GitHub token (they start with gho_); a Google token is never kept.
  const pt = h.get('provider_token') || '';
  const github = via !== 'google' && /^gh[opsu]_/.test(pt);
  if (github) { setGhAuth(pt); forgetMe(); }
  // Email links arrive the same way: type is "signup" (address confirmed) or "recovery" (password reset).
  const type = ['signup', 'recovery', 'magiclink', 'invite', 'email_change'].includes(h.get('type')) ? h.get('type') : '';
  return { ok: true, github, type, provider: github ? 'github' : type ? 'email' : via || (user && user.app_metadata && user.app_metadata.provider) || '' };
}
// Pages that care (account.html) await this before rendering.
export const oauthResult = (enabled && typeof location !== 'undefined')
  ? completeOAuthRedirect().catch(e => ({ error: e.message })) : Promise.resolve(null);

// ---- Data ----
const rest = async (path, opts = {}) => call('/rest/v1/' + path, { ...opts, token: await accessToken() });

export async function deleteCloudData() {
  await rest(`learner_state?key=in.(${Object.keys(STORES).join(',')})`, { method: 'DELETE', headers: { Prefer: 'return=minimal' } });
  // Pause automatic sync, or the next check would upload this browser's copy straight back.
  localStorage.setItem(BASE_KEY, JSON.stringify({ user: session().id, paused: true }));
}

// Delete the account itself (Edge Function `account`). The server cascades the learner's synced
// state, tutor usage and audit results. This browser then forgets the session, the GitHub
// connection and the verified-audit cache, and, if asked, the local progress as well.
export async function deleteAccount({ clearLocal = false } = {}) {
  const r = await fetch(`${BACKEND.url}/functions/v1/account`, {
    method: 'POST',
    headers: { apikey: BACKEND.key, Authorization: `Bearer ${await accessToken()}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ confirm: 'delete' }),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok || !j.deleted) throw new Error(j.error || `The account could not be deleted (HTTP ${r.status}).`);
  for (const k of [SESSION_KEY, BASE_KEY, 'galaxy-verified-v1']) localStorage.removeItem(k);
  clearGhAuth(); forgetMe();
  if (clearLocal) for (const k of Object.values(STORES)) localStorage.removeItem(k);
}

let running = null;
// Automatic syncs pass { auto: true }; they stop after the learner deletes their synced data,
// until the learner presses Sync now.
export function syncNow(opts = {}) { return running || (running = doSync(opts).finally(() => { running = null; })); }
export const paused = () => { const b = readJson(localStorage, BASE_KEY); const s = session(); return !!(b && b.paused && s && b.user === s.id); };

async function doSync({ auto = false } = {}) {
  const s = session();
  if (!enabled || !s) return { state: 'signed-out', changedLocal: false };
  if (auto && paused()) return { state: 'paused', changedLocal: false };
  const rows = await rest('learner_state?select=key,value,updated_at', { method: 'GET' });
  const server = Object.fromEntries((rows || []).map(r => [r.key, r.value]));
  const saved = readJson(localStorage, BASE_KEY);
  // The base belongs to one account: on first sync for an account, the two sides are unioned.
  const base = saved && saved.user === s.id && isObj(saved.stores) ? saved.stores : {};
  const next = {};
  let changedLocal = false;
  for (const [key, lsKey] of Object.entries(STORES)) {
    const local = readJson(localStorage, lsKey);
    const merged = fromMergeable(key, merge3(toMergeable(key, base[key]), toMergeable(key, local), toMergeable(key, server[key])));
    if (!same(merged, local)) {
      if (merged === undefined) localStorage.removeItem(lsKey); else localStorage.setItem(lsKey, JSON.stringify(merged));
      changedLocal = true;
    }
    if (merged !== undefined && !same(merged, server[key])) {
      await rest('learner_state?on_conflict=user_id,key', { body: { key, value: merged },
        headers: { Prefer: 'resolution=merge-duplicates,return=minimal' } });
    }
    if (merged !== undefined) next[key] = merged;
  }
  localStorage.setItem(BASE_KEY, JSON.stringify({ user: s.id, at: new Date().toISOString(), stores: next }));
  return { state: 'synced', changedLocal };
}

export const lastSync = () => { const b = readJson(localStorage, BASE_KEY); return b && b.at ? b.at : null; };
const localChanged = () => {
  if (paused()) return false;
  const b = readJson(localStorage, BASE_KEY), stores = (b && b.stores) || {};
  return Object.entries(STORES).some(([k, ls]) => !same(readJson(localStorage, ls), stores[k]));
};

// ---- Automatic sync on every page ----
function mark(state, title) {
  const a = document.querySelector('nav a[href="./account.html"]');
  if (a) { a.dataset.sync = state; a.title = title; }
  document.dispatchEvent(new CustomEvent('galaxy-sync', { detail: { state, title } }));
}
const typing = () => { const e = document.activeElement; return !!e && /^(INPUT|TEXTAREA|SELECT)$/.test(e.tagName); };

async function tick(initial) {
  if (!session()) { mark('off', 'Not signed in: progress is kept in this browser only'); return; }
  try {
    const r = await syncNow({ auto: true });
    if (r.state === 'paused') { mark('stale', 'Sync paused after you deleted your synced data'); return; }
    mark('ok', `Synced ${new Date().toLocaleTimeString()}`);
    if (!r.changedLocal) return;
    // Pages read their stores once at load, so changes from another device need a reload.
    const last = Number(sessionStorage.getItem(RELOAD_KEY) || 0);
    if (Date.now() - last > 10000 && (initial || !typing())) {
      sessionStorage.setItem(RELOAD_KEY, String(Date.now()));
      location.reload();
    } else {
      mark('stale', 'Changes arrived from another device: reload to see them');
    }
  } catch (e) {
    mark(session() ? 'error' : 'off', session() ? `Sync failed: ${e.message}` : 'Signed out: the session expired');
  }
}

if (enabled && typeof document !== 'undefined') {
  oauthResult.then(() => tick(true));
  setInterval(() => { if (session() && localChanged()) tick(false); }, 4000);
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') tick(false); });
}
