-- Applied to the Supabase project "learning-platform" (ref cxwwkwmmuktcloqgxzwt) on 2026-11-27.
-- "Audit me": one row per verification the platform ran on a learner's project. Written only by the
-- audit Edge Function (service role); learners can read their own rows and nothing else, so a
-- verified result cannot be created or edited from a browser.
create table public.project_audits (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users (id) on delete cascade,
  project text not null check (length(project) <= 200),
  audit_version text not null check (length(audit_version) <= 64),
  repo text not null check (length(repo) <= 300),
  commit_sha text not null check (commit_sha ~ '^[0-9a-f]{40}$'),
  verdict text not null check (verdict in ('verified', 'failed')),
  summary jsonb not null,
  answers jsonb not null,
  checks jsonb not null,
  review jsonb not null,
  model text not null default '',
  created_at timestamptz not null default now()
);
create index project_audits_user_created on public.project_audits (user_id, created_at desc);
alter table public.project_audits enable row level security;
create policy "learners read their own project audits" on public.project_audits
  for select to authenticated using ((select auth.uid()) = user_id);
revoke all on public.project_audits from anon, authenticated;
grant select on public.project_audits to authenticated;
comment on table public.project_audits is
  'Results of the platform''s automated project audit ("Audit me"). Inserted only by the audit Edge Function.';
