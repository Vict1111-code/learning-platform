// Self-service account deletion (PRD AC-6).
//
// POST { confirm: "delete" } with the learner's own access token. The function checks who is
// asking with /auth/v1/user, then deletes that one user with the service role. Every learner table
// (learner_state, tutor_usage, project_audits) references auth.users ON DELETE CASCADE, so the
// learner's synced progress, tutor usage and audit results go with the account.
// Nothing is logged except failures; the user id is never returned to anyone else.

const SUPABASE_URL = Deno.env.get("SUPABASE_URL")!;
const ANON_KEY = Deno.env.get("SUPABASE_ANON_KEY")!;
const SERVICE_KEY = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const reply = (status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...CORS, "Content-Type": "application/json" } });
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return reply(405, { error: "Use POST." });
  const auth = req.headers.get("Authorization") || "";
  if (!auth.startsWith("Bearer ")) return reply(401, { error: "Sign in first." });
  if (!SERVICE_KEY) return reply(503, { error: "Account deletion is not configured on the server." });

  let body: any;
  try { body = await req.json(); } catch { return reply(400, { error: "Invalid request." }); }
  if (!body || body.confirm !== "delete") return reply(400, { error: 'Type "delete" to confirm.' });

  const who = await fetch(`${SUPABASE_URL}/auth/v1/user`, { headers: { apikey: ANON_KEY, Authorization: auth } });
  if (!who.ok) return reply(401, { error: "Your session has expired. Sign in again." });
  const user = await who.json();
  if (!user || typeof user.id !== "string" || !UUID.test(user.id)) return reply(401, { error: "Your session has expired. Sign in again." });

  const del = await fetch(`${SUPABASE_URL}/auth/v1/admin/users/${user.id}`, {
    method: "DELETE",
    headers: { apikey: SERVICE_KEY, Authorization: `Bearer ${SERVICE_KEY}` },
  });
  if (!del.ok && del.status !== 404) {
    console.error("account delete failed", del.status);
    return reply(502, { error: "The account could not be deleted. Try again in a minute." });
  }
  return reply(200, { deleted: true });
});
