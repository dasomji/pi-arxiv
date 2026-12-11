# Verification toolbox

Wrappers use `scripts/check.mjs#run`: one result line, full diagnostic output in ignored `.kitchen/logs/`. Underlying diagnostics print directly and are captured by the wrappers.

| Check                | Coverage                                                                                                                    | Runtime / output                    | Use                                                   |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- | ----------------------------------------------------- |
| `npm run check:fast` | Changed-file Prettier, full TypeScript, all retained assertions, all doc references; full-file fallback with no changed set | Roughly 5–30 s / one line plus log  | Each commit; full-suite fallback for this small suite |
| `npm run check:full` | Whole-repository formatting and fast coverage plus package dry run                                                          | Roughly 10–60 s / one line plus log | Handoff and Ubuntu CI                                 |
| `npm run typecheck`  | TypeScript project (`tsconfig.json#compilerOptions`)                                                                        | Roughly 2–10 s / diagnostics        | Editing extension code                                |
| `npm run test`       | XML/stream bounds, UTF-8 and cancellation (`test/security.test.mjs#test`)                                                   | Roughly 1–10 s / assertions         | Editing protected behavior; both wrappers             |
| `npm pack --dry-run` | Published allowlist (`package.json#files`)                                                                                  | Roughly 1–5 s / file list           | Release preparation; full wrapper                     |

File selection: `scripts/check.mjs#selected`. References: `scripts/check_refs.py#main`, including README explicitly. CI: `.github/workflows/check.yml#check`; existing publication/CI gates remain intact.

Install with `npm run hooks:install` (`scripts/install-hooks.mjs#marker`). `scripts/kitchen-hook.mjs#snapshot` checks staged bytes in a disposable snapshot, preserves unstaged edits and chains existing hooks. Reconcile partially staged dependency manifests before testing because the installed dependencies belong to the worktree.

## Manual host check and coverage limits

Load the checkout in a disposable Pi profile with an explicit outside-checkout PI_ARXIV_LIBRARY. Inspect search, exact lookup and Markdown-fetch registration and library selection (`extensions/index.ts#piArxiv`, `extensions/index.ts#configureLibrary`). The local security suite uses fake responses; it does not prove normal search/lookup/fetch results, third-party availability, rate limits or paper quality.

Limitation: a live Pi host/network journey is manual and is not claimed by this tooling/docs adoption. Web/device journeys, database migration, app-login seeding and web-service boot are inapplicable to this in-process extension. No no-op journey command was added.

## Contract applicability: S1 and D2

Daniel's decisions 10+11, "Nutzer-Sache, n.a.", apply to this package. Runtime logins, keys, configuration and generated output belong to the user; S1 and D2 are not applicable to that user-owned state (`extensions/index.ts#configureLibrary`, `extensions/index.ts#saveMarkdown`). Isolate manual development runs from real user state.

No Daniel-owned developer/CI secrets are required by the checked-in tooling. Publishing uses npm OIDC trusted publishing (`.github/workflows/publish.yml#publish`, `.github/workflows/publish.yml#permissions`), without a stored npm token. There is therefore no S1 Phase linkage requirement for this migration. This does not claim that users' credentials or existing output were inspected or migrated.

The migration adds Prettier and keeps the existing `npm run typecheck` gate on the base compiler version, TypeScript 7.0.2 (`package-lock.json#node_modules/typescript`). No TypeScript-aware ESLint parser is added because its peer range would downgrade that compiler. Semantic checking remains in `package.json#scripts`; separate lint coverage is absent.
