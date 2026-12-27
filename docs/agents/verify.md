# Verification toolbox

Wrappers use `scripts/check.mjs#run`: one result line, full diagnostic output in ignored `.kitchen/logs/` (`.gitignore`). For individual checks, define this helper once in a POSIX-compatible shell (sh, bash or zsh) at the repository root:

```sh
check() (
  name=$1
  shift
  mkdir -p .kitchen/logs || exit
  log=$(mktemp ".kitchen/logs/$name.XXXXXX") || exit
  if "$@" >"$log" 2>&1; then
    printf 'PASS: %s; log: %s\n' "$name" "$log"
  else
    status=$?
    printf 'FAIL: %s (exit %s); log: %s\n' "$name" "$status" "$log"
    exit "$status"
  fi
)
```

The helper saves stdout and stderr, prints one result line, and returns the command's exit status.

| Check                               | Coverage                                                                                                                    | Runtime / output                    | Use                                                   |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- | ----------------------------------------------------- |
| `npm run check:fast --silent`       | Changed-file Prettier, full TypeScript, all retained assertions, all doc references; full-file fallback with no changed set | Roughly 5–30 s / one line plus log  | Each commit; full-suite fallback for this small suite |
| `npm run check:full --silent`       | Whole-repository formatting and fast coverage plus package dry run                                                          | Roughly 10–60 s / one line plus log | Handoff and Ubuntu CI                                 |
| `check typecheck npm run typecheck` | TypeScript project (`tsconfig.json#compilerOptions`)                                                                        | Roughly 2–10 s / one line plus log  | Editing extension code                                |
| `check test npm run test`           | XML/stream bounds, UTF-8 and cancellation (`test/security.test.mjs#test`)                                                   | Roughly 1–10 s / one line plus log  | Editing protected behavior; both wrappers             |
| `check package npm pack --dry-run`  | Published allowlist (`package.json#files`)                                                                                  | Roughly 1–5 s / one line plus log   | Release preparation; full wrapper                     |

File selection: `scripts/check.mjs#selected`. References: `scripts/check_refs.py#main`, including README explicitly. CI: `.github/workflows/check.yml#check`; existing publication/CI gates remain intact.

Install with `npm run hooks:install` (`scripts/install-hooks.mjs#marker`). `scripts/kitchen-hook.mjs#snapshot` checks staged bytes in a disposable snapshot, preserves unstaged edits and chains existing hooks. Reconcile partially staged dependency manifests before testing because the installed dependencies belong to the worktree.

## Manual host check and coverage limits

Load the checkout in a disposable Pi profile with an explicit outside-checkout PI_ARXIV_LIBRARY. Inspect search, exact lookup and Markdown-fetch registration and library selection (`extensions/index.ts#piArxiv`, `extensions/index.ts#configureLibrary`). The local security suite uses fake responses; it does not prove normal search/lookup/fetch results, third-party availability, rate limits or paper quality.

Before tagging a release, run one live arXiv search, lookup and Markdown fetch in a disposable Pi profile with an external library. CI only parses a toy feed (`test/security.test.mjs#test`); it does not exercise a real response through `extensions/index.ts#searchPapers`.

Limitation: a live Pi host/network journey is manual and is not covered by automated checks. Web/device journeys, database migration, app-login seeding and web-service boot are inapplicable to this in-process extension.

## Runtime ownership and compiler compatibility

Follow the [runtime ownership decision](../out-of-scope/managed-runtime-state.md#repository-managed-runtime-state) and isolate manual development runs from real user state. Limitation: these checks do not inspect or migrate user credentials or existing output.

Separate lint coverage remains absent; semantic checking runs through `package.json#scripts`. See the [compiler compatibility rationale](../adr/0002-lint-compiler-compatibility.md#0002--preserve-compiler-compatibility) before adding a parser.
