-- Applied to the Supabase project "learning-platform" (ref cxwwkwmmuktcloqgxzwt) on 2026-11-26.
-- Daily AI-tutor question count per learner. Learners can read their own count; only the
-- functions below change it, so the limit cannot be reset from the browser.
create table public.tutor_usage (
  user_id uuid not null references auth.users (id) on delete cascade,
  day date not null default (now() at time zone 'utc')::date,
  questions integer not null default 0 check (questions >= 0),
  primary key (user_id, day)
);
alter table public.tutor_usage enable row level security;
create policy "learners read their own tutor usage" on public.tutor_usage
  for select to authenticated using ((select auth.uid()) = user_id);
revoke all on public.tutor_usage from anon, authenticated;
grant select on public.tutor_usage to authenticated;

-- Take one question from today's allowance. Returns the questions left, or raises when none are.
create or replace function public.tutor_take(daily_limit integer default 20) returns integer
language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid();
  used integer;
  cap integer := least(greatest(coalesce(daily_limit, 20), 0), 20);
begin
  if uid is null then raise exception 'not signed in' using errcode = '28000'; end if;
  insert into public.tutor_usage (user_id, day, questions)
    values (uid, (now() at time zone 'utc')::date, 1)
    on conflict (user_id, day) do update set questions = public.tutor_usage.questions + 1
    returning questions into used;
  if used > cap then
    update public.tutor_usage set questions = cap where user_id = uid and day = (now() at time zone 'utc')::date;
    raise exception 'daily tutor limit reached' using errcode = 'P0001', hint = 'limit';
  end if;
  return cap - used;
end $$;

-- Give a question back when the model call fails, so errors do not use up the allowance.
create or replace function public.tutor_refund() returns void
language plpgsql security definer set search_path = '' as $$
begin
  update public.tutor_usage set questions = greatest(questions - 1, 0)
    where user_id = auth.uid() and day = (now() at time zone 'utc')::date;
end $$;

revoke execute on function public.tutor_take(integer) from public, anon;
revoke execute on function public.tutor_refund() from public, anon;
grant execute on function public.tutor_take(integer) to authenticated;
grant execute on function public.tutor_refund() to authenticated;
