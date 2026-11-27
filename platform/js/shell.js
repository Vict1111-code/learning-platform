// The app frame every page shares: sidebar navigation, top bar (search, recent activity, account),
// theme toggle and the mobile drawer. A page declares <body data-page="…"> and puts its content in
// <main class="page">; this module builds the rest around it.
import { session, enabled, signOut, signInHref } from './sync.js';
import { esc } from './progress.js';
import { recentActivity, timeAgo } from './path.js';

const P = {
  logo: '<ellipse cx="12" cy="12" rx="10" ry="4.2" transform="rotate(-28 12 12)"/><circle cx="12" cy="12" r="2.6" fill="currentColor"/>',
  home: '<path d="M3 10.5 12 3l9 7.5"/><path d="M5.5 9v12h13V9"/><path d="M10 21v-6h4v6"/>',
  dashboard: '<rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/>',
  book: '<path d="M2 4h6a4 4 0 0 1 4 4v13a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v13a3 3 0 0 1 3-3h7z"/>',
  code: '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
  users: '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
  award: '<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
  briefcase: '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M2 13h20"/>',
  library: '<path d="m16 6 4 14"/><path d="M12 6v14"/><path d="M8 8v12"/><path d="M4 4v16"/>',
  help: '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
  moon: '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
  bell: '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/>',
  menu: '<path d="M4 6h16M4 12h16M4 18h16"/>',
  check: '<path d="M20 6 9 17l-5-5"/>',
  checkCircle: '<circle cx="12" cy="12" r="10"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
  clock: '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
  circle: '<circle cx="12" cy="12" r="9"/>',
  dotCircle: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5" fill="currentColor"/>',
  play: '<path d="m7 4 13 8-13 8z"/>',
  save: '<path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><path d="M17 21v-8H7v8M7 3v5h8"/>',
  arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  back: '<path d="M19 12H5M11 18l-6-6 6-6"/>',
  external: '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
  calendar: '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
  waves: '<path d="M2 7c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/><path d="M2 12c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/><path d="M2 17c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/>',
  layers: '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
  file: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>',
  shield: '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
  sparkles: '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
  logout: '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="m16 17 5-5-5-5M21 12H9"/>',
  user: '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
  map: '<path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>',
  github: '<path fill="currentColor" stroke="none" d="M12 .5C5.7.5.5 5.7.5 12c0 5.1 3.3 9.4 7.9 10.9.6.1.8-.3.8-.6v-2c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.3-1.3-5.3-5.7 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.7 18.3 5 18.3 5c.6 1.7.2 2.9.1 3.2.8.8 1.2 1.9 1.2 3.1 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A11.5 11.5 0 0 0 23.5 12C23.5 5.7 18.3.5 12 .5z"/>',
  google: '<path fill="#4285F4" stroke="none" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.8z"/><path fill="#34A853" stroke="none" d="M12 24c3.2 0 6-1.1 7.9-2.9l-3.9-3c-1.1.7-2.4 1.2-4 1.2-3.1 0-5.7-2.1-6.6-4.9h-4v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" stroke="none" d="M5.4 14.4a7.2 7.2 0 0 1 0-4.7V6.6h-4a12 12 0 0 0 0 10.8z"/><path fill="#EA4335" stroke="none" d="M12 4.8c1.7 0 3.3.6 4.5 1.8l3.4-3.4A12 12 0 0 0 1.4 6.6l4 3.1C6.3 6.9 8.9 4.8 12 4.8z"/>',
};
export const icon = (name, cls = '') => `<svg class="i ${cls}" viewBox="0 0 24 24" aria-hidden="true">${P[name] || ''}</svg>`;

export const NAV = [
  ['home', 'index.html', 'Home', 'home'],
  ['dashboard', 'dashboard.html', 'Dashboard', 'dashboard'],
  ['curriculum', 'curriculum.html', 'Curriculum', 'book'],
  ['workspace', 'workspace.html', 'Workspace', 'code'],
  ['audits', 'audits.html', 'Peer Audits', 'users'],
  ['competencies', 'competencies.html', 'Competencies', 'award'],
  ['portfolio', 'portfolio.html', 'Portfolio', 'briefcase'],
  ['library', 'library.html', 'Library', 'library'],
];

// ---- Theme ----
const THEME_KEY = 'galaxy-theme';
export const theme = () => document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light';
function setTheme(t) {
  document.documentElement.dataset.theme = t;
  try { localStorage.setItem(THEME_KEY, t); } catch (e) { /* private mode */ }
  const b = document.querySelector('.themebtn');
  if (b) { b.innerHTML = icon(t === 'dark' ? 'sun' : 'moon'); b.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'); }
  document.dispatchEvent(new CustomEvent('galaxy-theme', { detail: t }));
}

// ---- Frame ----
function initials(s) {
  let own = '';
  try { own = (JSON.parse(localStorage.getItem('galaxy-portfolio-v1') || '{}') || {}).name || ''; } catch (e) { /* none */ }
  const src = (String(own).trim() || s.name || s.email || '?').replace(/@.*/, '');
  return src.split(/[\s._-]+/).filter(Boolean).slice(0, 2).map(w => w[0].toUpperCase()).join('') || '?';
}
function avatarHtml(s, size = '') {
  return s && s.avatar
    ? `<img class="avatar ${size}" src="${esc(s.avatar)}" alt="" referrerpolicy="no-referrer">`
    : `<span class="avatar ${size}" aria-hidden="true">${esc(s ? initials(s) : '')}</span>`;
}

function mount() {
  const page = document.body.dataset.page || '';
  const main = document.querySelector('main.page');
  if (!main || document.querySelector('.app')) return;
  const app = document.createElement('div');
  app.className = 'app';
  const s = session();
  app.innerHTML = `
    <aside class="side" aria-label="Main">
      <a class="brand" href="./index.html"><span class="logo">${icon('logo')}</span>01Edu Galaxy</a>
      <nav>${NAV.map(([id, href, label, ic]) => `<a class="nav" href="./${href}"${id === page ? ' aria-current="page"' : ''}>${icon(ic)}${label}</a>`).join('')}</nav>
      <div class="bottom">
        <a class="nav" href="../curriculum/README.md">${icon('help')}Help</a>
        <button class="themebtn" type="button"></button>
      </div>
    </aside>
    <div class="content">
      <header class="topbar">
        <button class="iconbtn menu" type="button" aria-label="Open menu">${icon('menu')}</button>
        <div class="search" role="search">
          ${icon('search')}
          <input type="search" id="gsearch" placeholder="Search exercises, guides, resources…" autocomplete="off" aria-label="Search exercises, guides, resources">
          <div class="results" id="gresults" hidden></div>
        </div>
        <span class="spacer"></span>
        <div class="rel"><button class="iconbtn" id="bell" type="button" aria-label="Recent activity" aria-expanded="false">${icon('bell')}</button>
          <div class="popover" id="bellpop" hidden></div></div>
        <div class="rel">${s
          ? `<button class="iconbtn" id="me" type="button" aria-label="Account menu" aria-expanded="false" style="width:auto;padding:0">${avatarHtml(s)}</button>`
          : (enabled ? `<a class="btn sm" href="${esc(signInHref())}">Sign in</a>` : '')}
          <div class="popover" id="mepop" hidden></div></div>
      </header>
    </div>`;
  main.parentNode.insertBefore(app, main);
  app.querySelector('.content').appendChild(main);
  setTheme(theme());

  app.querySelector('.themebtn').onclick = () => setTheme(theme() === 'dark' ? 'light' : 'dark');
  app.querySelector('.menu').onclick = () => app.classList.toggle('open');
  app.addEventListener('click', e => { if (e.target === app) app.classList.remove('open'); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { app.classList.remove('open'); closePops(); } });

  wireBell(); wireMe(s); wireSearch();
  welcome();
  // Verified project audits live on the server: refresh this browser's copy in the background.
  // The audits page refreshes itself; elsewhere, new results reload the page once.
  if (s && page !== 'audits') {
    import('./verified.js').then(async m => {
      const before = localStorage.getItem('galaxy-verified-v1');
      await m.refreshVerified();
      const k = 'galaxy-verified-reloaded';
      if (localStorage.getItem('galaxy-verified-v1') !== before && before !== null && Date.now() - Number(sessionStorage.getItem(k) || 0) > 10000) {
        sessionStorage.setItem(k, String(Date.now())); location.reload();
      }
    }).catch(() => { /* offline: keep the cached copy */ });
  }
}

// First visit: say once how progress works, since nothing here can be ticked by hand.
const WELCOME_KEY = 'galaxy-welcome-v1';
function welcome() {
  try { if (localStorage.getItem(WELCOME_KEY) || window.top !== window.self && !location.search.includes('welcome')) return; } catch (e) { return; }
  const d = document.createElement('dialog');
  d.className = 'welcome';
  d.setAttribute('aria-labelledby', 'wl-h');
  const step = (ic, title, text) => `<li><span class="wi">${icon(ic)}</span><div><b>${title}</b><p>${text}</p></div></li>`;
  d.innerHTML = `
    <form method="dialog">
      <p class="eyebrow">Welcome to 01Edu Galaxy</p>
      <h2 id="wl-h">Progress here is earned, not ticked</h2>
      <ol>
        ${step('map', 'Follow the path', 'Start in a Piscine, then move out through the Galaxy tracks. The Home page and the Galaxy always show what is next.')}
        ${step('check', 'Exercises complete themselves', 'Pass the official tests in the Workspace, or, where an exercise has no browser tests, confirm its checklist and save your solution to GitHub.')}
        ${step('shield', 'Projects complete through an audit', 'Push your project to GitHub, answer its audit questions and choose <i>Audit me</i>: the server checks your repository and answers before it counts.')}
        ${step('layers', 'Steps unlock at 80%', 'Each step opens once the required work before it is 80% complete, so you can skip around a little but not run ahead.')}
      </ol>
      <p class="note">${icon('user')}Signing in is optional: it syncs your progress between devices and enables the AI tutor and audits.</p>
      <div class="actions">
        <a class="btn" href="./galaxy.html" data-go>See the Galaxy</a>
        <button class="btn primary" value="ok" autofocus>Start learning</button>
      </div>
    </form>`;
  document.body.appendChild(d);
  const seen = () => { try { localStorage.setItem(WELCOME_KEY, new Date().toISOString()); } catch (e) { /* private mode */ } };
  d.addEventListener('close', () => { seen(); d.remove(); });
  d.querySelector('[data-go]').addEventListener('click', seen);
  d.showModal();
}

function closePops(except) {
  for (const [btn, pop] of [['bell', 'bellpop'], ['me', 'mepop']]) {
    if (pop === except) continue;
    const p = document.getElementById(pop), b = document.getElementById(btn);
    if (p) p.hidden = true; if (b) b.setAttribute('aria-expanded', 'false');
  }
}
document.addEventListener('click', e => { if (!e.target.closest('.rel')) closePops(); if (!e.target.closest('.search')) { const r = document.getElementById('gresults'); if (r) r.hidden = true; } });

function toggle(btn, pop, fill) {
  const p = document.getElementById(pop);
  const open = p.hidden;
  closePops(pop);
  if (open) fill(p);
  p.hidden = !open;
  document.getElementById(btn).setAttribute('aria-expanded', String(open));
}

function wireBell() {
  const ev = recentActivity(8);
  const b = document.getElementById('bell');
  if (ev.some(e => Date.now() - Date.parse(e.at) < 86400000)) b.insertAdjacentHTML('beforeend', '<span class="dot"></span>');
  b.onclick = () => toggle('bell', 'bellpop', p => {
    const list = recentActivity(8);
    p.innerHTML = '<h3>Recent activity</h3>' + (list.length ? '<ul class="list">' + list.map(e =>
      `<li>${icon(e.kind === 'gh' ? 'github' : e.kind === 'ok' ? 'checkCircle' : 'users', '')}<span class="grow">${e.href ? `<a href="${esc(e.href)}"${/^https:/.test(e.href) ? ' target="_blank" rel="noopener"' : ''} style="color:inherit;text-decoration:none">${esc(e.text)}</a>` : esc(e.text)}</span><span class="when">${esc(timeAgo(e.at))}</span></li>`).join('') + '</ul>'
      : '<p class="empty">Nothing yet. Passing tests, saving to GitHub and recording audits show up here.</p>');
  });
}

function wireMe(s) {
  const b = document.getElementById('me');
  if (!b) return;
  b.onclick = () => toggle('me', 'mepop', p => {
    p.innerHTML = `<div class="who"><b>${esc(s.name || 'Signed in')}</b><div class="muted" style="font-size:0.8rem">${esc(s.email || '')}</div></div>
      <a class="item" href="./account.html">${icon('user')}Account and integrations</a>
      <a class="item" href="./portfolio.html">${icon('briefcase')}My portfolio</a>
      <button class="item" type="button" id="signout">${icon('logout')}Sign out</button>`;
    p.querySelector('#signout').onclick = async () => { await signOut(); location.reload(); };
  });
}

// ---- Global search over every exercise and project ----
let INDEX = null;
async function searchIndex() {
  if (!INDEX) {
    INDEX = Promise.all([
      fetch('./data/library.json').then(r => r.json()),
      fetch('./data/workspace.json').then(r => r.ok ? r.json() : { exercises: [] }).catch(() => ({ exercises: [] })),
    ]).then(([lib, ws]) => {
      const testable = new Set(ws.exercises.map(e => e.p));
      return lib.items.map(i => ({ n: i.n, t: i.title || i.n, p: i.p, ctx: i.ctx, project: !String(i.unit).startsWith('piscine-'),
                                   code: testable.has(i.p), key: `${i.n} ${i.title || ''} ${i.ctx}`.toLowerCase() }));
    }).catch(() => []);
  }
  return INDEX;
}
function wireSearch() {
  const input = document.getElementById('gsearch'), box = document.getElementById('gresults');
  let sel = -1;
  const run = async () => {
    const q = input.value.trim().toLowerCase();
    if (q.length < 2) { box.hidden = true; return; }
    const all = await searchIndex();
    const words = q.split(/\s+/);
    const hits = all.filter(x => words.every(w => x.key.includes(w)))
      .sort((a, b) => (b.n.toLowerCase().startsWith(q) - a.n.toLowerCase().startsWith(q)) || a.n.localeCompare(b.n)).slice(0, 8);
    sel = -1;
    box.innerHTML = hits.map(x => `<a href="${esc(x.code ? `./workspace.html?p=${encodeURIComponent(x.p)}` : '../' + x.p.split('/').map(encodeURIComponent).join('/'))}">
        <span>${esc(x.t)}</span><small>${esc(x.ctx)}</small>
        <span class="kind badge ${x.project ? 'info' : 'mute'}">${x.project ? 'project' : x.code ? 'exercise · tests' : 'exercise'}</span></a>`).join('')
      + `<a href="./library.html?q=${encodeURIComponent(input.value.trim())}"><span>Search the library for “${esc(input.value.trim())}”</span><small>Concepts and resources</small></a>`;
    box.hidden = false;
  };
  input.addEventListener('input', run);
  input.addEventListener('focus', () => { searchIndex(); if (input.value.trim().length >= 2) run(); });
  input.addEventListener('keydown', e => {
    const links = [...box.querySelectorAll('a')];
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault(); if (!links.length) return;
      sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + links.length) % links.length;
      links.forEach((a, i) => a.classList.toggle('on', i === sel));
    } else if (e.key === 'Enter') {
      const a = links[sel >= 0 ? sel : 0]; if (a) { e.preventDefault(); location.href = a.href; }
    }
  });
}

mount();
