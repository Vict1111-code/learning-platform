-- Applied to the Supabase project "learning-platform" (ref cxwwkwmmuktcloqgxzwt) on 2026-11-26.
-- One row per learner per browser store the platform keeps: dashboard ticks, portfolio, audit reviews.
create table public.learner_state (
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  key text not null check (key in ('progress', 'portfolio', 'audits')),
  value jsonb not null,
  updated_at timestamptz not null default now(),
  primary key (user_id, key),
  constraint learner_state_value_size check (pg_column_size(value) <= 1048576)
);

comment on table public.learner_state is
  'Synced copy of a learner''s platform stores (galaxy-progress-v1, galaxy-portfolio-v1, galaxy-audits-v1). Each learner sees only their own rows.';

create or replace function public.learner_state_touch() returns trigger
language plpgsql set search_path = '' as $$
begin
  new.updated_at := now();
  return new;
end $$;

create trigger learner_state_touch before insert or update on public.learner_state
  for each row execute function public.learner_state_touch();

alter table public.learner_state enable row level security;

create policy "learners read their own state" on public.learner_state
  for select to authenticated using ((select auth.uid()) = user_id);
create policy "learners insert their own state" on public.learner_state
  for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "learners update their own state" on public.learner_state
  for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "learners delete their own state" on public.learner_state
  for delete to authenticated using ((select auth.uid()) = user_id);

revoke all on public.learner_state from anon;
grant select, insert, update, delete on public.learner_state to authenticated;
revoke execute on function public.learner_state_touch() from public, anon, authenticated;
