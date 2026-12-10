# PDF extraction fallback

Decision: agent: gpt-6.1-sol, high, Codex, for the adoption scope. Keep PDF-only extraction outside this migration: it adds a converter/runtime dependency and a new failure surface to the existing arxiv2md seam (`extensions/index.ts#fetchMarkdownFromArxiv2md`). This is not a permanent product prohibition or a claimed historical Daniel decision.
