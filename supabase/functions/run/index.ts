// Run Go or Rust code from the Workspace and return its output (owner decision, 27 November 2026).
//
// POST { lang: "go" | "rust", code, main? } with the learner's access token.
//   1. checks who is asking (/auth/v1/user) and takes one run from today's allowance
//      (public.run_take, 100 a day) so the public playgrounds are not flooded from here;
//   2. forwards the code to the public Go Playground (go.dev) or Rust Playground
//      (play.rust-lang.org) and returns { ok, stdout, stderr, compile, remaining }.
// Output only: a run never completes an exercise (that stays checklist + GitHub).
//
// Go: a `package main` file runs as it is. Any other package (Go Piscine exercises are usually
// `package piscine`) runs with the learner's `main` program, which imports it by its package name.
// `github.com/01-edu/z01` cannot be fetched by the playground, so a stand-in with the same
// PrintRune is supplied. Rust: a file without `fn main` gets the learner's `main` appended.
// The code is not stored or logged here; the playgrounds' own terms apply to what they receive.

const SUPABASE_URL = Deno.env.get("SUPABASE_URL")!;
const ANON_KEY = Deno.env.get("SUPABASE_ANON_KEY")!;
const DAILY_LIMIT = 100;
const MAX = 64000;
const GO_URL = "https://go.dev/_/compile?backend=";
const RUST_URL = "https://play.rust-lang.org/execute";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const reply = (status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...CORS, "Content-Type": "application/json" } });
const str = (v: unknown) => (typeof v === "string" ? v : "");
const cut = (s: string, n = 20000) => (s.length > n ? s.slice(0, n) + "\n… (output cut)" : s);

const Z01 = `package z01

import (
\t"os"
\t"unicode/utf8"
)

// PrintRune writes one rune to standard output, like the 01Edu z01 package.
func PrintRune(r rune) error {
\tb := make([]byte, 4)
\tn := utf8.EncodeRune(b, r)
\t_, err := os.Stdout.Write(b[:n])
\treturn err
}
`;
const Z01_PATH = "github.com/01-edu/z01";

function goProgram(code: string, main: string): { body?: string; error?: string } {
  const pkg = /^\s*package\s+([A-Za-z_]\w*)/m.exec(code)?.[1];
  if (!pkg) return { error: "The file needs a package clause, such as `package main` or `package piscine`." };
  const usesZ01 = code.includes(Z01_PATH) || main.includes(Z01_PATH);
  if (pkg === "main" && !usesZ01) return { body: code };
  const files: [string, string][] = [];
  const req: string[] = [], rep: string[] = [];
  if (usesZ01) { req.push(`\t${Z01_PATH} v0.0.0`); rep.push(`replace ${Z01_PATH} => ./z01`); }
  if (pkg === "main") {
    files.push(["prog.go", code]);
  } else {
    if (!/^\s*package\s+main\b/m.test(main) || !/\bfunc\s+main\s*\(\s*\)/.test(main)) {
      return { error: `This file is \`package ${pkg}\`, so it needs a program to call it: write one in "main.go for trying" (package main, func main).` };
    }
    files.push(["prog.go", main]);
    req.push(`\t${pkg} v0.0.0`); rep.push(`replace ${pkg} => ./${pkg}`);
    files.push([`${pkg}/go.mod`, `module ${pkg}\n\ngo 1.22\n` + (usesZ01 ? `\nrequire ${Z01_PATH} v0.0.0\n\nreplace ${Z01_PATH} => ../z01\n` : "")]);
    files.push([`${pkg}/${pkg}.go`, code]);
  }
  if (usesZ01) { files.push(["z01/go.mod", `module ${Z01_PATH}\n\ngo 1.22\n`]); files.push(["z01/z01.go", Z01]); }
  const gomod = `module play\n\ngo 1.22\n\nrequire (\n${req.join("\n")}\n)\n\n${rep.join("\n")}\n`;
  return { body: [["go.mod", gomod], ...files].map(([n, c]) => `-- ${n} --\n${c.endsWith("\n") ? c : c + "\n"}`).join("") };
}

async function runGo(code: string, main: string) {
  const p = goProgram(code, main);
  if (p.error) return { ok: false, stdout: "", stderr: "", compile: p.error };
  const form = new URLSearchParams({ version: "2", withVet: "true", body: p.body! });
  const r = await fetch(GO_URL, { method: "POST", body: form, signal: AbortSignal.timeout(25000) });
  if (!r.ok) throw new Error(`The Go Playground answered ${r.status}.`);
  const j = await r.json();
  const events = Array.isArray(j.Events) ? j.Events : [];
  const stdout = events.filter((e: any) => e.Kind === "stdout").map((e: any) => str(e.Message)).join("");
  const stderr = events.filter((e: any) => e.Kind === "stderr").map((e: any) => str(e.Message)).join("");
  const compile = [str(j.Errors), str(j.VetErrors)].filter(Boolean).join("\n");
  return { ok: !compile && !/^panic:|exit status [1-9]/m.test(stderr), stdout, stderr, compile };
}

async function runRust(code: string, main: string) {
  const hasMain = /\bfn\s+main\s*\(\s*\)/.test(code);
  if (!hasMain && !/\bfn\s+main\s*\(\s*\)/.test(main)) {
    return { ok: false, stdout: "", stderr: "", compile: 'This file has no `fn main()`. Write one in "main.rs for trying" to call your code.' };
  }
  const src = hasMain ? code : `${code}\n\n// ---- main for trying (not saved) ----\n${main}`;
  const r = await fetch(RUST_URL, {
    method: "POST", headers: { "Content-Type": "application/json" }, signal: AbortSignal.timeout(30000),
    body: JSON.stringify({ channel: "stable", mode: "debug", edition: "2021", crateType: "bin", tests: false, backtrace: false, code: src }),
  });
  if (!r.ok) throw new Error(`The Rust Playground answered ${r.status}.`);
  const j = await r.json();
  const err = str(j.stderr).split("\n").filter((l) => !/^\s*(Compiling|Finished|Running) /.test(l)).join("\n").trim();
  const ok = !!j.success;
  const compileFailed = !ok && /error(\[E\d+\])?:/.test(err) && !str(j.stdout);
  return { ok, stdout: str(j.stdout), stderr: compileFailed ? "" : err, compile: compileFailed ? err : "" };
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return reply(405, { error: "Use POST." });
  const auth = req.headers.get("Authorization") || "";
  if (!auth.startsWith("Bearer ")) return reply(401, { error: "Sign in to run code." });

  let body: any;
  try { body = await req.json(); } catch { return reply(400, { error: "Invalid request." }); }
  const lang = str(body?.lang), code = str(body?.code), main = str(body?.main);
  if (lang !== "go" && lang !== "rust") return reply(400, { error: "Run supports Go and Rust." });
  if (!code.trim()) return reply(400, { error: "Write some code first." });
  if (code.length > MAX || main.length > MAX) return reply(413, { error: "The code is too long to run here (64 KB at most)." });

  const who = await fetch(`${SUPABASE_URL}/auth/v1/user`, { headers: { apikey: ANON_KEY, Authorization: auth } });
  if (!who.ok) return reply(401, { error: "Your session has expired. Sign in again." });
  const take = await fetch(`${SUPABASE_URL}/rest/v1/rpc/run_take`, {
    method: "POST",
    headers: { apikey: ANON_KEY, Authorization: auth, "Content-Type": "application/json" },
    body: JSON.stringify({ daily_limit: DAILY_LIMIT }),
  });
  if (!take.ok) {
    const t = await take.text();
    if (t.includes("daily run limit")) return reply(429, { error: `You have used today's ${DAILY_LIMIT} runs. The allowance resets at midnight UTC.`, remaining: 0 });
    console.error("run_take failed", take.status, t.slice(0, 200));
    return reply(500, { error: "Could not check your run allowance." });
  }
  const remaining = Number(await take.json());

  const started = Date.now();
  try {
    const out = lang === "go" ? await runGo(code, main) : await runRust(code, main);
    return reply(200, { ...out, stdout: cut(out.stdout), stderr: cut(out.stderr), compile: cut(out.compile), ms: Date.now() - started, remaining });
  } catch (e) {
    const timeout = e instanceof DOMException && e.name === "TimeoutError";
    console.error("run failed", lang, timeout ? "timeout" : String(e).slice(0, 200));
    return reply(502, { error: timeout ? "The playground took too long to answer. Try again." : `Could not reach the ${lang === "go" ? "Go" : "Rust"} Playground. Try again in a minute.`, remaining });
  }
});
