# 0002 · Preserve compiler compatibility

Extracted from the existing verification guide during the contract upgrade; no new owner decision or historical author is inferred.

Keep the compiler rather than downgrade it solely to accommodate a TypeScript-aware lint parser. The existing verification setup uses semantic checking and formatting without a separate lint parser (`package.json#scripts`, `package.json#devDependencies`, `scripts/check.mjs#run`).

Limitation: the earlier parser/compiler compatibility assessment has not been revalidated against current dependencies. Check compatibility before adding a parser; this record is not a permanent prohibition on lint coverage.
