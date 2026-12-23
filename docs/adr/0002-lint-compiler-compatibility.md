# 0002 · Preserve compiler compatibility

Keep the compiler rather than downgrade it solely to accommodate a TypeScript-aware lint parser. The existing verification setup uses semantic checking and formatting without a separate lint parser (`package.json#scripts`, `package.json#devDependencies`, `scripts/check.mjs#run`).

Checked 2026-12-23: [typescript-eslint 8.77.0](https://registry.npmjs.org/typescript-eslint/8.77.0) requires TypeScript `>=4.8.4 <6.1.0`, which excludes the pinned TypeScript 7.1.2 (`package.json#devDependencies`). Recheck compatibility before adding a parser; this is not a permanent prohibition on lint coverage.
