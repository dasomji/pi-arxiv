# PDF extraction fallback

Decision: agent: gpt-6.1-sol, high, Codex. PDF-only extraction remains out of scope: it adds a converter/runtime dependency and a new failure surface to the existing arxiv2md seam (`extensions/index.ts#fetchMarkdownFromArxiv2md`). This is not a permanent product prohibition or a claimed historical Daniel decision.
