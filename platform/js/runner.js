// Runs official 01Edu JavaScript tests against a learner's code, inside a Web Worker so that an
// infinite loop cannot freeze the page (the workspace terminates the worker on a time limit).
//
// This re-implements the two browser-compatible modes of the upstream runner, js/tests/test.mjs
// at the pinned commit:
//   function mode (<name>_test.js): learner code + test module, then each exported test in order,
//     with the same tools (eq, fail, wait, randStr, between, upperFirst, code, path, ctx).
//   inline mode (<name>.json): each case is evaluated with the learner's code spliced in at
//     "// Your code", with equal() and saveArguments() in scope.
// Like upstream, a run stops at the first failing test, comments are stripped from the code the
// tests inspect, and a solution containing the word "import" is refused.

const post = (type, data = {}) => self.postMessage({ type, ...data });

// Upstream sets these before loading any test.
self.window = self;
self.global = self;
self.fetch = () => {
  // The upstream tester's stand-in: tests that need fetch install their own fake.
  const accessBody = async () => { throw Error('body unavailable') };
  return Promise.resolve({ ok: false, type: 'basic', status: 500, statusText: 'Internal Server Error', json: accessBody, text: accessBody });
};

// ---- console output goes to the workspace ----
const fmt = v => {
  if (typeof v === 'string') return v;
  try { return show(v); } catch (e) { return String(v); }
};
for (const level of ['log', 'info', 'warn', 'error']) {
  console[level] = (...args) => post('log', { level, text: args.map(fmt).join(' ') });
}

// ---- deepStrictEqual, close to Node's semantics ----
function show(v, depth = 0, seen = new Set()) {
  if (typeof v === 'string') return depth ? JSON.stringify(v) : JSON.stringify(v);
  if (typeof v === 'number') return Object.is(v, -0) ? '-0' : String(v);
  if (typeof v === 'bigint') return v + 'n';
  if (typeof v === 'function') return `[Function: ${v.name || 'anonymous'}]`;
  if (typeof v === 'symbol' || typeof v === 'boolean' || v == null) return String(v);
  if (seen.has(v)) return '[Circular]';
  if (depth > 4) return Array.isArray(v) ? '[Array]' : '[Object]';
  seen.add(v);
  try {
    if (v instanceof Date) return isNaN(v) ? 'Invalid Date' : v.toISOString();
    if (v instanceof RegExp || v instanceof Error) return String(v);
    if (v instanceof Map) return `Map(${v.size}) {${[...v].map(([k, x]) => `${show(k, depth + 1, seen)} => ${show(x, depth + 1, seen)}`).join(', ')}}`;
    if (v instanceof Set) return `Set(${v.size}) {${[...v].map(x => show(x, depth + 1, seen)).join(', ')}}`;
    if (Array.isArray(v)) return `[${v.map(x => show(x, depth + 1, seen)).join(', ')}]`;
    const keys = Object.keys(v);
    const name = Object.getPrototypeOf(v) === null ? '[Object: null prototype] ' : '';
    return `${name}{${keys.map(k => `${/^[A-Za-z_$][\w$]*$/.test(k) ? k : JSON.stringify(k)}: ${show(v[k], depth + 1, seen)}`).join(', ')}}`;
  } finally { seen.delete(v); }
}

function deepSame(a, b, memo = new Map()) {
  if (Object.is(a, b)) return true;
  if (typeof a !== 'object' || typeof b !== 'object' || a === null || b === null) return false;
  if (Object.getPrototypeOf(a) !== Object.getPrototypeOf(b)) return false;
  if (Object.prototype.toString.call(a) !== Object.prototype.toString.call(b)) return false;
  if (memo.get(a) === b) return true;
  memo.set(a, b);
  if (a instanceof Date && !Object.is(a.getTime(), b.getTime())) return false;
  if (a instanceof RegExp && (String(a) !== String(b) || a.lastIndex !== b.lastIndex)) return false;
  if (a instanceof Error && (a.message !== b.message || a.name !== b.name)) return false;
  for (const Box of [Number, String, Boolean]) {
    if (a instanceof Box && !Object.is(a.valueOf(), b.valueOf())) return false;
  }
  if (Array.isArray(a) && a.length !== b.length) return false;
  if (a instanceof Map) {
    if (a.size !== b.size) return false;
    for (const [k, v] of a) {
      if (b.has(k)) { if (!deepSame(v, b.get(k), memo)) return false; continue; }
      if (typeof k !== 'object' || k === null) return false;
      let found = false;
      for (const [k2, v2] of b) if (deepSame(k, k2, memo) && deepSame(v, v2, memo)) { found = true; break; }
      if (!found) return false;
    }
  }
  if (a instanceof Set) {
    if (a.size !== b.size) return false;
    for (const v of a) {
      if (b.has(v)) continue;
      if (typeof v !== 'object' || v === null) return false;
      let found = false;
      for (const u of b) if (deepSame(v, u, memo)) { found = true; break; }
      if (!found) return false;
    }
  }
  const ka = Object.keys(a), kb = Object.keys(b);
  if (ka.length !== kb.length) return false;
  for (const k of ka) {
    if (!Object.prototype.hasOwnProperty.call(b, k) || !deepSame(a[k], b[k], memo)) return false;
  }
  const sa = Object.getOwnPropertySymbols(a).filter(s => Object.prototype.propertyIsEnumerable.call(a, s));
  const sb = Object.getOwnPropertySymbols(b).filter(s => Object.prototype.propertyIsEnumerable.call(b, s));
  if (sa.length !== sb.length) return false;
  for (const s of sa) if (!deepSame(a[s], b[s], memo)) return false;
  return true;
}

class AssertionError extends Error { constructor(m) { super(m); this.name = 'AssertionError'; } }
function deepStrictEqual(actual, expected) {
  if (!deepSame(actual, expected)) {
    throw new AssertionError(`Expected values to be strictly deep-equal:\n  actual:   ${show(actual)}\n  expected: ${show(expected)}`);
  }
  return true;
}

// Tests sometimes delete String and Array methods to forbid them. Like upstream, eq() puts them
// back while comparing, then removes them again.
const props = [String, Array].flatMap(({ prototype }) => Object.getOwnPropertyNames(prototype)
  .map(key => ({ key, value: prototype[key], src: prototype })))
  .filter(p => typeof p.value === 'function');
const restoreAll = () => { for (const p of props) p.src[p.key] = p.value; };
const eq = (a, b) => {
  const changed = props.filter(p => !p.src[p.key]);
  for (const p of changed) p.src[p.key] = p.value;
  try { return deepStrictEqual(a, b); }
  finally { for (const p of changed) p.src[p.key] = undefined; }
};
const tools = {
  eq,
  fail: fn => { try { fn(); } catch (err) { return true; } },
  wait: delay => new Promise(s => setTimeout(s, delay)),
  randStr: (n = 7) => Math.random().toString(36).slice(2, n),
  between: (min, max) => { max || (max = min, min = 0); return Math.floor(Math.random() * (max - min) + min); },
  upperFirst: str => str[0].toUpperCase() + str.slice(1),
};

// The upstream "very crude" comment removal, kept as is: tests read this to check how code is written.
const sanitize = raw => raw.replace(/\/\*[\s\S]*?\*\/|\/\/.*/g, '').trim();
const errText = e => (e && e.message) ? `${e.name && e.name !== 'Error' ? e.name + ': ' : ''}${e.message}` : String(e);

async function runFunction(name, test, raw) {
  const code = sanitize(raw);
  if (code.includes('import')) return post('done', { ok: false, error: 'import keyword not allowed' });
  const parts = test.split('// /*/ // ⚡');
  const [inject, testCode] = parts.length < 2 ? ['', test] : parts;
  const combined = `${inject.trim()}\n${raw.replace(inject.trim(), '').trim()}\n;${testCode.trim()}\n`;
  const url = URL.createObjectURL(new Blob([combined], { type: 'text/javascript' }));
  let mod;
  try { mod = await import(url); }
  catch (e) { restoreAll(); return post('done', { ok: false, error: `Unable to execute ${name}:\n${errText(e)}` }); }
  finally { URL.revokeObjectURL(url); }
  const { setup, tests } = mod;
  Object.assign(tools, { code, path: `${name}.js` });
  try { tools.ctx = (await (setup && setup(tools))) || {}; }
  catch (e) { restoreAll(); return post('done', { ok: false, error: `Test setup failed:\n${errText(e)}` }); }
  for (const [i, t] of tests.entries()) {
    let timer;
    try {
      const r = await Promise.race([t(tools), new Promise((s, f) => { timer = setTimeout(f, 10000, Error('Time limit reached (10s)')); })]);
      if (!r) throw Error('Test failed');
      post('result', { i, ok: true });
    } catch (e) {
      restoreAll();
      post('result', { i, ok: false, source: t.toString(), error: errText(e) });
      return post('done', { ok: false, passed: i, total: tests.length });
    } finally { clearTimeout(timer); }
  }
  restoreAll();
  post('done', { ok: true, passed: tests.length, total: tests.length });
}

function runInline(json, raw) {
  const cases = JSON.parse(json);
  const code = sanitize(raw);
  if (code.includes('import')) return post('done', { ok: false, error: 'import keyword not allowed' });
  const consoleLog = console.log;
  for (const [i, { description, code: testCode }] of cases.entries()) {
    const restore = [];
    const saveArguments = (src, key) => {
      const saved = [], fn = src[key];
      src[key] = (...args) => { saved.push(args); return fn(...args); };
      restore.push(() => { src[key] = fn; });
      return saved;
    };
    const [provided, tests] = testCode.includes('// Your code') ? testCode.split('// Your code') : ['', testCode];
    const fullCode = `${provided ? '// Provided setup' : ''}\n${provided.trim()}\n\n// Your code\n${code};\n\n// The tests\n${tests.trim()};`.trim();
    try {
      evaluate(fullCode, deepStrictEqual, saveArguments);
      post('result', { i, ok: true, desc: description });
    } catch (e) {
      post('result', { i, ok: false, desc: description, source: fullCode, error: errText(e) });
      return post('done', { ok: false, passed: i, total: cases.length });
    } finally {
      for (const r of restore.reverse()) r();
      console.log = consoleLog;
      restoreAll();
    }
  }
  post('done', { ok: true, passed: cases.length, total: cases.length });
}

// Direct eval, so the test code sees equal and saveArguments exactly as upstream's eval does.
// eslint-disable-next-line no-unused-vars
function evaluate(fullCode, equal, saveArguments) { return eval(fullCode); }

self.onmessage = async ({ data }) => {
  try {
    if (data.mode === 'function') await runFunction(data.name, data.test, data.code);
    else if (data.mode === 'inline') runInline(data.test, data.code);
    else post('done', { ok: false, error: `mode ${data.mode} cannot run in the browser` });
  } catch (e) {
    post('done', { ok: false, error: errText(e) });
  }
};
