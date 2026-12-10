# Trust log

## 2026-12-10 · Contract adoption scope

- Case: Add repository documentation and verification gates without publishing the package or changing installed user copies.
- Proposal: Apply the dry-run toolbox, retaining every existing check and publication gate.
- Decision: Daniel, "implement the toolbox your gap list proposes (check:fast, check:full, declared absences with reasons). List it in the PR; Daniel objects only where he disagrees. Never remove, skip or weaken an existing test, hook, CI job or gate." Source: migration IMPLEMENT.md, standing decisions of 2026-12-10.
- Scope: Contract migration; shared PIEXT mapping; no tickets; parent thread reviews and merges.
- Rule: none.
- Link: https://github.com/dasomji/pi-arxiv/compare/main...kitchen/contract-v5
