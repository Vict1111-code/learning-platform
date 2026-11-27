// A small, escaping Markdown renderer for curriculum text: steps, code, quotes, lists, tables
// (shown as preformatted text) and links. Only http(s) links are ever produced, and every piece
// of source text is escaped before any markup is added.
import { esc } from './progress.js';
function link(raw, base, text) {
  const u = raw.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
  let url; try { url = new URL(u, base); } catch (e) { return text; }
  if (url.protocol !== 'http:' && url.protocol !== 'https:') return text;
  return `<a href="${esc(url.href)}" target="_blank" rel="noopener">${text}</a>`;
}
export function inline(s, base) {
  return s.split(/(`[^`]+`)/).map(part => {
    if (/^`[^`]+`$/.test(part)) return `<code>${esc(part.slice(1, -1))}</code>`;
    let h = esc(part);
    h = h.replace(/!\[([^\]]*)\]\(([^)\s]+)[^)]*\)/g, (m, a, u) => link(u, base, `[image: ${a || 'figure'}]`));
    h = h.replace(/!\[([^\]]*)\]\[[^\]]*\]/g, (m, a) => `[image: ${a || 'figure'}]`);
    h = h.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, t, u) => link(u, base, t));
    h = h.replace(/(^|[\s(])(https?:\/\/[^\s<)]+)/g, (m, pre, u) => pre + link(u, base, u));
    return h.replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>');
  }).join('');
}
// With { headings: true }, level 1-4 headings render as headings (for statements); otherwise
// every heading renders as a step line, which is how audits use them.
export function md(text, base, { headings = false } = {}) {
  const out = [], lines = text.split('\n');
  let para = [], i = 0;
  const flush = () => { if (para.length) out.push(`<p>${inline(para.join(' '), base)}</p>`); para = []; };
  const LIST = /^\s*([-*+]|\d+\.)\s+/;
  while (i < lines.length) {
    // A fence closes only on a line of at least as many of the same character, and nothing else
    // (CommonMark), so a 4+ backtick fence can contain lines that start with ```.
    const l = lines[i], f = l.match(/^\s*(`{3,}|~{3,})/);
    if (f) {
      flush(); const buf = []; i++;
      const close = new RegExp(`^\\s*${f[1][0] === '`' ? '`' : '~'}{${f[1].length},}\\s*$`);
      while (i < lines.length && !close.test(lines[i])) buf.push(lines[i++]);
      i++; out.push(`<pre><code>${esc(buf.join('\n'))}</code></pre>`); continue;
    }
    if (!l.trim()) { flush(); i++; continue; }
    const hm = l.match(/^(#{1,6}) +(.*)$/);
    if (hm) {
      flush();
      const lv = hm[1].length;
      out.push(headings && lv <= 4 ? `<h${lv + 2} class="mdh">${inline(hm[2], base)}</h${lv + 2}>` : `<p class="step">${inline(hm[2], base)}</p>`);
      i++; continue;
    }
    if (/^\s*(-{3,}|\*{3,})\s*$/.test(l)) { flush(); i++; continue; }
    if (/^\s*\[[^\]]+\]:\s*\S/.test(l)) { i++; continue; }          // reference-style link definition
    if (/^\s*\|/.test(l)) {
      flush(); const buf = [];
      while (i < lines.length && /^\s*\|/.test(lines[i])) buf.push(lines[i++]);
      out.push(`<pre>${esc(buf.join('\n'))}</pre>`); continue;
    }
    if (/^\s*>/.test(l)) { flush(); out.push(`<blockquote>${inline(l.replace(/^\s*>\s?/, ''), base)}</blockquote>`); i++; continue; }
    if (LIST.test(l)) {
      flush(); const ordered = /^\s*\d/.test(l), buf = [];
      while (i < lines.length && LIST.test(lines[i])) buf.push(lines[i++].replace(LIST, ''));
      const tag = ordered ? 'ol' : 'ul';
      out.push(`<${tag}>${buf.map(x => `<li>${inline(x, base)}</li>`).join('')}</${tag}>`); continue;
    }
    if (/^ {4,}\S/.test(l) && !para.length) {
      const buf = [];
      while (i < lines.length && (/^ {4,}/.test(lines[i]) || !lines[i].trim())) buf.push(lines[i++]);
      out.push(`<pre><code>${esc(buf.join('\n').replace(/\s+$/, ''))}</code></pre>`); continue;
    }
    para.push(l.trim()); i++;
  }
  flush();
  return out.join('');
}

// Statement and study guide live in one README: the guide starts at its first known heading.
const GUIDE = /^## (?:Overview|Learning Objectives|Prerequisites|Skills, Tech Stack|Reconstruction learning guide|(?:Curated )?Learning Resources)/m;
export function splitGuide(text) {
  const cut = text.search(GUIDE);
  return [cut > 0 ? text.slice(0, cut) : text, cut > 0 ? text.slice(cut).replace(/\n---\s*\n+\*\*Navigation:\*\*[^\n]*\n?$/, '') : ''];
}
