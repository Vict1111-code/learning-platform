-- Applied to the Supabase project "learning-platform" (ref cxwwkwmmuktcloqgxzwt) on 2026-11-26.
-- Allow the coding workspace's store (code and passed exercises) to sync as well.
alter table public.learner_state drop constraint learner_state_key_check;
alter table public.learner_state add constraint learner_state_key_check
  check (key in ('progress', 'portfolio', 'audits', 'workspace'));
comment on table public.learner_state is
  'Synced copy of a learner''s platform stores (galaxy-progress-v1, galaxy-portfolio-v1, galaxy-audits-v1, galaxy-workspace-v1). Each learner sees only their own rows.';
