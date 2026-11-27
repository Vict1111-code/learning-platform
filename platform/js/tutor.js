// The AI tutor panel, shared by the Workspace (Piscine exercises) and project pages.
// It calls the Edge Function `tutor` with the statement, the question, recent turns and, only when
// the learner ticks the box, their code and last result. Hints and explanations, not answers:
// the server keeps a solution guard and a daily allowance (20 questions).
import { icon } from './shell.js';
import { esc } from './progress.js';
import { md } from './markdown.js';
import { session, enabled, accessToken, signInHref } from './sync.js';
import { BACKEND } from './backend.js';

let uid = 0;
export function tutorHtml({ share = 'Share my code and last result', placeholder = 'How should I start?', what = 'the statement' } = {}) {
  const head = `<div class="card-head" style="margin-bottom:4px"><h2>${icon('sparkles')} AI Tutor</h2><span class="badge mute">Gemini</span></div>
    <p class="muted" style="font-size:0.78rem;margin:0">Hints and explanations, not answers. It sees ${esc(what)}${share ? ', and what you share only if you tick the box' : ''}.
      On Gemini’s free tier Google may use and review what is sent, so share no personal information.</p>`;
  if (!enabled) return head + '<p class="muted">The tutor needs the platform backend, which is turned off in this copy.</p>';
  if (!session()) return head + `<p style="margin:10px 0 0"><a href="${esc(signInHref())}">Sign in</a> to ask the tutor (20 questions a day).</p>`;
  return head + `<div class="chat" data-t="chat" aria-live="polite"></div>
    <label class="sr" for="tq-${++uid}">Your question</label><textarea id="tq-${uid}" data-t="q" maxlength="1500" placeholder="${esc(placeholder)}"></textarea>
    <div class="row"><button class="btn primary sm" data-t="ask">Ask</button>
      ${share ? `<label><input type="checkbox" data-t="share"> ${esc(share)}</label>` : ''}<span data-t="left"></span></div>`;
}

// ctx: { chat: [] (kept by the caller so the conversation survives re-renders), name(), statement(),
//        base() (URL that relative links in answers resolve against), shared() → { code, tests } }
export function mountTutor(root, ctx) {
  const q = k => root.querySelector(`[data-t="${k}"]`);
  const render = () => {
    const box = q('chat');
    if (!box) return;
    box.innerHTML = ctx.chat.map(m => m.role === 'user' ? `<div class="q">${esc(m.content)}</div>`
      : m.role === 'assistant' ? `<div class="a doc">${md(m.content, ctx.base())}</div>` : `<div class="a err">${esc(m.content)}</div>`).join('');
    box.scrollTop = box.scrollHeight;
  };
  render();
  if (!q('ask')) return;
  const ask = async () => {
    const text = q('q').value.trim();
    if (!text) { q('q').focus(); return; }
    const share = !!(q('share') && q('share').checked);
    const history = ctx.chat.filter(m => m.role !== 'error').slice(-6);
    ctx.chat.push({ role: 'user', content: text }); render();
    q('q').value = ''; q('ask').disabled = true; q('left').textContent = 'Thinking…';
    try {
      const s = share && ctx.shared ? ctx.shared() : { code: '', tests: '' };
      const r = await fetch(`${BACKEND.url}/functions/v1/tutor`, { method: 'POST',
        headers: { apikey: BACKEND.key, Authorization: `Bearer ${await accessToken()}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({ exercise: ctx.name(), statement: String(ctx.statement() || '').slice(0, 12000), question: text, history,
          code: String(s.code || '').slice(0, 8000), tests: String(s.tests || '').slice(0, 4000) }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw Object.assign(new Error(j.error || `The tutor could not answer (HTTP ${r.status}).`), { left: j.remaining });
      ctx.chat.push({ role: 'assistant', content: String(j.answer) });
      q('left').textContent = `${j.remaining} left today`;
    } catch (err) {
      ctx.chat.push({ role: 'error', content: err.message });
      q('left').textContent = typeof err.left === 'number' ? `${err.left} left today` : '';
    } finally { if (q('ask')) q('ask').disabled = false; render(); }
  };
  q('ask').onclick = ask;
  q('q').addEventListener('keydown', ev => { if (ev.key === 'Enter' && (ev.ctrlKey || ev.metaKey)) { ev.preventDefault(); ask(); } });
}
