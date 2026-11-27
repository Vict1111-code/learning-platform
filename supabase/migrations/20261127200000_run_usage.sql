-- Daily code-run count per learner for the Workspace Run button (Edge Function `run`, which
-- forwards Go and Rust code to the public Go and Rust playgrounds). Same pattern as tutor_usage:
-- learners can read their own count; only run_take() changes it.
create table public.run_usage (
  user_id uuid not null references auth.users (id) on delete cascade,
  day date not null default (now() at time zone 'utc')::date,
  runs integer not null default 0 check (runs >= 0),
  primary key (user_id, day)
);
alter table public.run_usage enable row level security;
create policy "learners read their own run usage" on public.run_usage
  for select to authenticated using ((select auth.uid()) = user_id);
revoke all on public.run_usage from anon, authenticated;
grant select on public.run_usage to authenticated;

-- Take one run from today's allowance (at most 100). Returns the runs left, or raises when none are.
create or replace function public.run_take(daily_limit integer default 100) returns integer
language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid();
  used integer;
  cap integer := least(greatest(coalesce(daily_limit, 100), 0), 100);
begin
  if uid is null then raise exception 'not signed in' using errcode = '28000'; end if;
  insert into public.run_usage (user_id, day, runs)
    values (uid, (now() at time zone 'utc')::date, 1)
    on conflict (user_id, day) do update set runs = public.run_usage.runs + 1
    returning runs into used;
  if used > cap then
    update public.run_usage set runs = cap where user_id = uid and day = (now() at time zone 'utc')::date;
    raise exception 'daily run limit reached' using errcode = 'P0001', hint = 'limit';
  end if;
  return cap - used;
end $$;

revoke execute on function public.run_take(integer) from public, anon;
grant execute on function public.run_take(integer) to authenticated;
