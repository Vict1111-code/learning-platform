-- Applied to the Supabase project "learning-platform" (ref cxwwkwmmuktcloqgxzwt) on 2026-11-26.
-- A refund callable by learners would let them reset their own daily limit. Nobody may call it;
-- a question whose model call fails still counts. (Dropping the function was declined by the
-- tool's permission check, so it is left in place, unused and not executable.)
revoke execute on function public.tutor_refund() from public, anon, authenticated;
comment on function public.tutor_refund() is 'Unused and not callable: learners must not be able to reset their tutor limit.';
