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

## 2026-12-11 · Merge #2 (protobufjs 7.6.4/7.6.5 → 7.6.6, lockfile only) under R1

- Case: security sweep PR #2 refreshes only `package-lock.json`: the nested development copy of protobufjs under the Pi SDK chain moves from 7.6.4/7.6.5 to 7.6.6 (GHSA-85hq-9rm8-3w8q, GHSA-vr58-973w-rrxh). No packaged source, manifest, API or credential change. A merge to `main` publishes nothing; npm publication runs only on `v*` tags.
- Proposal: audit run 2026-12-11; merge once the PR CI added by the contract v5 PR is green on the exact head.
- Decision: rule R1 (dependency PRs, level 3) in the installed register, kitchen release 9d0f05a2ae; Daniel's 2026-12-10 decision in the Audit-Entscheidungen thread, "Erst CI, dann Updates" (first PR CI per Pi extension, then merge the protobufjs PRs on green, no publish).
- Scope: this PR only; squash merge after green CI on the head carrying this entry. No tag, no npm publish.
- Rule: R1.
- Link: https://github.com/dasomji/pi-arxiv/pull/2

## 2026-12-14 · Merge #4 (weekly dependency update) under R1

- Case: weekly dependency PR #4 changes only version entries in `package.json` and the matching `package-lock.json` entries: runtime dependency fast-xml-parser 5.10.1 → 5.12.1 (minor; no default or entity-handling change; an unmatched closing tag no longer throws, and strnum 2.5 can type numeric-looking text differently), plus devDependencies @types/node and typebox pinned from `latest` to 26.6.12 and 1.4.9, and prettier 3.10.3. Nothing is published at merge. Watch: CI has no parsing test, so run one live arXiv search before the next tagged release. Cross-family consequence check (Claude Opus): agree.
- Proposal: audit run 2026-12-14; merge once CI is green on the exact head carrying this entry.
- Decision: rule R1 (dependency PRs, level 3) in the installed register, kitchen release 9d0f05a2ae.
- Scope: this PR only; squash merge after green CI on the head; an exact revert is covered on failure.
- Rule: R1.
- Link: https://github.com/dasomji/pi-arxiv/pull/4

## 2026-12-21 · Merge #5 (weekly dependency update) under R1

- Case: weekly dependency PR #5 changes only version entries in `package.json` and `package-lock.json`: `typebox` 1.4.9 → 1.4.10 (dev and peer) and the dev dependency `typescript`, whose specifier goes from `latest` to `7.1.2` (locked 7.0.2 → 7.1.2), so it no longer floats. No runtime effect. Undone by an exact revert; nothing deploys on merge.
- Proposal: audit run 2026-12-21; cross-family consequence check (Claude Opus): agree, covered.
- Decision: rule R1 (dependency PRs, level 3) in the installed register, kitchen release 9d0f05a2ae.
- Scope: this PR only; squash merge after green CI on the exact head carrying this entry; an exact revert is covered on failure.
- Rule: R1.
- Link: https://github.com/dasomji/pi-arxiv/pull/5
