# Development

Use the Node release selected by `.github/workflows/check.yml#check` and Python 3 for `scripts/check_refs.py#main`.

```sh
npm ci
npm run hooks:install
npm run check:fast
```

In a disposable Pi profile, load this checkout explicitly rather than an installed copy. Use `pi -e .` and inspect the manifest (`package.json#pi`); the entry point is `extensions/index.ts#piArxiv`. No database or application-login seeding applies to this in-process extension. Keep runtime stores outside the checkout and local evidence under ignored `.kitchen/` (`.gitignore`).

Limitation: Phase linkage is pending bootstrap/app access. Do not copy Pi host credentials into the checkout. Once linked, inject owned configuration with `phase run 'pi -e .'`; host authentication remains in the host's storage.

Set the non-secret `PI_ARXIV_LIBRARY` to a product-owned folder outside every checkout (`extensions/index.ts#configureLibrary`). The default recommendation is derived by `extensions/index.ts#recommendedLibraryPath`; saved content is written by `extensions/index.ts#saveMarkdown`. Limitation: custom paths are user-controlled and have no worktree guard. Do not copy, move or delete an existing user's library for development.
