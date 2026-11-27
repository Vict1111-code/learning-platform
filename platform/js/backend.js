// Supabase project the platform syncs to. The publishable key is meant to ship in browser code:
// it identifies the project, and row-level security limits every signed-in learner to their own rows.
// Set url to '' to run the platform fully offline; every page still works from localStorage.
export const BACKEND = {
  url: 'https://cxwwkwmmuktcloqgxzwt.supabase.co',
  key: 'sb_publishable_Cs07vGMgei4Ws-kowwg3gg_1FmlZOz8',
  // GitHub access requested by "Sign in with GitHub". 'repo' lets learners save solutions to public
  // and private repositories; GitHub offers nothing narrower that covers private ones.
  githubScopes: 'repo',
  // GitHub's REST API. Only the test harness points this elsewhere.
  githubApi: 'https://api.github.com',
};
