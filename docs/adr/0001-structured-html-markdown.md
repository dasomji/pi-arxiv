# 0001 · Use structured HTML through arxiv2md

Recorded during adoption by agent: gpt-6.1-sol, high, Codex. This captures the existing choice, not historical authority.

Use arxiv2md for the Markdown body rather than implementing PDF extraction (`extensions/index.ts#fetchMarkdownFromArxiv2md`). This delegates conversion of structured arXiv HTML and avoids maintaining a local PDF conversion stack. The trade-off is an external API dependency and failure on papers the service cannot convert; no quality or availability guarantee is implied.
