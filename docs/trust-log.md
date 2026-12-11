# Trust log

## 2026-12-10 · Kitchen contract v5 migration

- Case: bring pi-arxiv to kitchen contract v5 (agent docs, verification toolbox, trust log); no deployment.
- Proposal: the agent's migration gap list and the verification toolbox listed in the PR.
- Decision: Daniel, "Alle aktiven jetzt" (migrate all active repos now), "Pauschal, Abweichungen im PR" (accept each proposed toolbox, objections in the PR) and "Du, nach CI + Review" (the orchestrating agent merges after green CI and a clean cross-family review); T3 thread of 2026-12-10.
- Scope: this migration PR; merged by the orchestrating agent after green CI on the head, a clean cross-family review with nothing weakened, and the deploy check afterwards.
- Rule: none.
- Link: https://github.com/dasomji/pi-arxiv/pull/3

## 2026-12-10 · User-owned runtime configuration and output (decisions 10+11)

- Case: whether S1 and D2 require Phase linkage or relocating users' runtime configuration and output for this package.
- Proposal: agent; apply decisions 10+11 to this Pi package and retain user-owned runtime setup and storage.
- Decision: Daniel, "Nutzer-Sache, n.a."; decisions 10+11 in the T3 thread of the KITCHEN-77 redesign, 2026-12-10.
- Scope: this migration PR; users' runtime logins, keys, configuration and output. Phase applies only to Daniel's developer/CI secrets, if any.
- Rule: none.
- Link: https://github.com/dasomji/pi-arxiv/pull/3
