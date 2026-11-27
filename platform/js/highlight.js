// Small syntax highlighter for the Workspace editor: comments, strings, numbers, keywords and
// function calls for the languages the Piscines use. It returns HTML for a <pre> drawn under a
// transparent <textarea>, so typing stays a plain textarea (no editor library, no dependency).

const KW = {
  go: 'break case chan const continue default defer else fallthrough for func go goto if import interface map package range return select struct switch type var nil true false iota',
  rs: 'as async await break const continue crate dyn else enum extern false fn for if impl in let loop match mod move mut pub ref return self Self static struct super trait true type unsafe use where while Some None Ok Err',
  js: 'async await break case catch class const continue debugger default delete do else export extends false finally for from function if import in instanceof let new null of return static super switch this throw true try typeof undefined var void while yield',
  java: 'abstract assert boolean break byte case catch char class const continue default do double else enum extends final finally float for if implements import instanceof int interface long native new null package private protected public return short static super switch synchronized this throw throws transient true false try void volatile while var record',
  py: 'and as assert async await break class continue def del elif else except False finally for from global if import in is lambda None nonlocal not or pass raise return True try while with yield self',
  sh: 'if then else elif fi for while until do done case esac in function return local export echo exit read set unset shift cd test',
  dart: 'abstract as async await break case catch class const continue default do dynamic else enum extends false final finally for if import in is late new null required return static super switch this throw true try var void while with Widget',
  sol: 'contract function returns return public private internal external view pure payable memory storage calldata mapping address uint uint256 int bool string bytes bytes32 event emit modifier require if else for while struct enum import pragma solidity constructor msg true false',
  c: 'auto break case char const continue default do double else enum extern float for goto if int long register return short signed sizeof static struct switch typedef union unsigned void volatile while NULL include define',
};
KW.ts = KW.js + ' interface type enum implements private public readonly';
KW.mjs = KW.cjs = KW.jsx = KW.js;
KW.h = KW.c;
KW.bash = KW.zsh = KW.sh;
const SETS = Object.fromEntries(Object.entries(KW).map(([k, v]) => [k, new Set(v.split(' '))]));
const HASH = new Set(['py', 'sh', 'bash', 'zsh']);           // '#' starts a comment
const NONE = new Set(['md', 'txt', 'json', 'html', 'css', 'tar', '']);

export function langOf(path) {
  const m = /\.([A-Za-z0-9]+)$/.exec(path || '');
  return m ? m[1].toLowerCase() : '';
}

const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));

export function highlight(src, lang) {
  // A newline at the end needs a character after it or the <pre> is one line short.
  const tail = src.endsWith('\n') || !src ? ' ' : '';
  if (NONE.has(lang) && lang !== 'json') return esc(src) + tail;
  const kw = SETS[lang] || new Set();
  const line = HASH.has(lang) ? '#[^\\n]*' : '\\/\\/[^\\n]*';
  const block = HASH.has(lang) ? (lang === 'py' ? '"""[\\s\\S]*?(?:"""|$)|\'\'\'[\\s\\S]*?(?:\'\'\'|$)' : '(?!)') : '\\/\\*[\\s\\S]*?(?:\\*\\/|$)';
  const str = lang === 'rs' ? '"(?:\\\\[\\s\\S]|[^"\\\\])*"?' : '"(?:\\\\.|[^"\\\\\\n])*"?|\'(?:\\\\.|[^\'\\\\\\n])*\'?|`[^`]*`?';
  const ident = HASH.has(lang) ? '[A-Za-z_]\\w*' : '[A-Za-z_$][\\w$]*';
  const rx = new RegExp(`(${block})|(${line})|(${str})|(\\b\\d[\\d_]*(?:\\.\\d+)?\\b)|(${ident})|(\\$\\{?\\w+\\}?)`, 'g');
  let out = '', last = 0, m;
  while ((m = rx.exec(src))) {
    if (m[0] === '') { rx.lastIndex++; continue; }
    out += esc(src.slice(last, m.index));
    const t = esc(m[0]);
    if (lang === 'json') out += m[3] ? `<span class="t-s">${t}</span>` : m[4] ? `<span class="t-n">${t}</span>` : t;
    else if (m[1] || m[2]) out += `<span class="t-c">${t}</span>`;
    else if (m[3]) out += `<span class="t-s">${t}</span>`;
    else if (m[4]) out += `<span class="t-n">${t}</span>`;
    else if (m[5]) out += kw.has(m[5]) ? `<span class="t-k">${t}</span>` : /^\s*\(/.test(src.slice(rx.lastIndex, rx.lastIndex + 40)) ? `<span class="t-f">${t}</span>` : /^[A-Z]/.test(m[5]) && lang !== 'sh' ? `<span class="t-t">${t}</span>` : t;
    else if (m[6]) out += lang === 'sh' || lang === 'bash' ? `<span class="t-v">${t}</span>` : t;
    else out += t;
    last = rx.lastIndex;
  }
  return out + esc(src.slice(last)) + tail;
}
