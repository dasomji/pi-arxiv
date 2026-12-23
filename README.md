# pi-arxiv

One Pi extension for arXiv discovery, exact lookup, and full-paper Markdown fetching.

## Tools

- `arxiv_search` — search arXiv by query/category with sorting and pagination.
- `arxiv_paper` — exact metadata lookup by arXiv ID or URL.
- `arxiv_fetch2md` — fetch a paper body as Markdown via [arxiv2md](https://arxiv2md.org/) and save it locally.

The conversion service's availability is not guaranteed. For why conversion uses an external service, see the [Markdown conversion decision](docs/adr/0001-structured-html-markdown.md#0001--use-structured-html-through-arxiv2md).

Tool registration: `extensions/index.ts#piArxiv`; metadata: `extensions/index.ts#searchPapers`, `extensions/index.ts#lookupPaper`; conversion: `extensions/index.ts#fetchMarkdownFromArxiv2md`. External conversion quality is an unverified service property.

## Library folder setup

Papers are saved to a local library folder. Configuration/discovery: `extensions/index.ts#configureLibrary`, `extensions/index.ts#discoverLibraries`; writes: `extensions/index.ts#saveMarkdown`.

On first fetch, if no folder is configured, the extension searches for likely paper/library folders such as `~/Documents/Papers`, `~/Papers`, `~/Research`, `~/Documents/Arxiv`, and Obsidian vaults. In interactive Pi it asks which one to use, offers a recommended `~/Documents/Arxiv` folder when none exists, and saves the choice in:

```text
~/.pi/agent/pi-arxiv/config.json
```

You can reconfigure any time:

```text
/arxiv-library
```

For non-interactive runs, set:

```bash
export PI_ARXIV_LIBRARY="$HOME/Documents/Arxiv"
```

or let the extension create/use `~/Documents/Arxiv`.

## Install

After publishing:

```bash
pi install npm:@wienerberliner/pi-arxiv
```

## Install while developing

From this package directory:

```bash
npm install
pi -e .
```

Or add this local package to project/user Pi settings.

## Credits

This extension was inspired by the Pi arXiv plugins that came before it:

- [pi-arxiv](https://pi.dev/packages/pi-arxiv?name=arxiv)
- [pi-arxivist](https://pi.dev/packages/pi-arxivist?name=arxiv)

## Notes

Bounds/deadline/cancellation: `extensions/fetch-text.ts#MAX_REMOTE_BYTES`, `extensions/fetch-text.ts#fetchBoundedText`, `extensions/fetch-text.ts#readBoundedText`; throttle: `extensions/index.ts#rateLimitArxivApi`.

- Remote XML and Markdown responses are limited to 20 MiB and 120 seconds per request, including body reads. Caller cancellation remains supported.
- arXiv API calls are throttled with a 3 second delay between requests, following arXiv's guidance for repeated API calls.
- `arxiv_fetch2md` depends on arxiv2md's public API and its rate limits.
- PDF-only arXiv papers may not have structured HTML; in that case arxiv2md may fail and a dedicated PDF extraction fallback would be needed.
