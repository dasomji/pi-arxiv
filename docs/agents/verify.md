# Verification toolbox

Wrappers use `scripts/check.mjs#run`: one result line, full diagnostic output in ignored `.kitchen/logs/`. Underlying diagnostics print directly and are captured by the wrappers.

| Check                | Coverage                                                                                                                           | Runtime / output                    | Use                                                   |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- | ----------------------------------------------------- |
| `npm run check:fast` | Changed-file Prettier/ESLint, full TypeScript, all retained assertions, all doc references; full-file fallback with no changed set | Roughly 5–30 s / one line plus log  | Each commit; full-suite fallback for this small suite |
| `npm run check:full` | Whole-repository formatting/lint and fast coverage plus package dry run                                                            | Roughly 10–60 s / one line plus log | Handoff and Ubuntu CI                                 |
| `npm run typecheck`  | TypeScript project (`tsconfig.json#compilerOptions`)                                                                               | Roughly 2–10 s / diagnostics        | Editing extension code                                |
| `npm run test`       | XML/stream bounds, UTF-8 and cancellation (`test/security.test.mjs#test`)                                                          | Roughly 1–10 s / assertions         | Editing protected behavior; both wrappers             |
| `npm pack --dry-run` | Published allowlist (`package.json#files`)                                                                                         | Roughly 1–5 s / file list           | Release preparation; full wrapper                     |

File selection: `scripts/check.mjs#selected`. Lint rules: `eslint.config.mjs#rules`. References: `scripts/check_refs.py#main`, including README explicitly. CI: `.github/workflows/check.yml#check`; existing publication/CI gates remain intact.

Install with `npm run hooks:install` (`scripts/install-hooks.mjs#marker`). `scripts/kitchen-hook.mjs#snapshot` checks staged bytes in a disposable snapshot, preserves unstaged edits and chains existing hooks. Reconcile partially staged dependency manifests before testing because the installed dependencies belong to the worktree.

## Manual host check and coverage limits

Load the checkout in a disposable Pi profile with an explicit outside-checkout PI_ARXIV_LIBRARY. Inspect search, exact lookup and Markdown-fetch registration and library selection (`extensions/index.ts#piArxiv`, `extensions/index.ts#configureLibrary`). The local security suite uses fake responses; it does not prove normal search/lookup/fetch results, third-party availability, rate limits or paper quality.

Limitation: a live Pi host/network journey is manual and is not claimed by this tooling/docs adoption. Web/device journeys, database migration, app-login seeding and web-service boot are inapplicable to this in-process extension. No no-op journey command was added.
