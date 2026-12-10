#!/usr/bin/env python3
"""Check that references in docs point at things that exist.

Kitchen ships this file; repos copy it unchanged (repo-contract V8) and run it
from check:fast. It checks only that reference targets exist, never whether
the statement around them is true. A symbol counts as present when it occurs as
a whole word in the file, even in a comment: a textual check that works for any
language, not a parser.

A reference is:
- a relative Markdown link target: [text](path) or [text](path#anchor);
- a repo path in inline code or in a shell code block, alone or inside a
  command: `src/auth.ts`, `python3 scripts/check.py fast`;
- `path#symbol` in inline code; when the whole span is one reference, the
  symbol is everything after `#`, so test names may contain spaces:
  `tests/auth.test.ts#rejects expired tokens`;
- a package script: `npm run check:fast`, `pnpm lint`, `yarn run build`.

A path counts only when its first segment exists in the repo or existed in its
Git history, so `origin/HEAD`, `.config/kitchen` or an example such as
`data/export.csv` are left alone, while a deleted file or directory is still
caught. Link other repositories' files with a URL. Paths with placeholders or
globs (`<ticket>`, `*`, `{a,b}`, `$VAR`), absolute or home paths, URLs and
paths ending in `/` are not checked. For Markdown targets the anchor must match
a heading. Put example commands for other projects in a non-shell fence
(```text) so they are not checked.

Usage: check_refs.py [DOC ...]
Default: AGENTS.md, GLOSSARY.md and docs/**/*.md except docs/work/ (plans name
files that do not exist yet).
"""
import json
from pathlib import Path
import re
import subprocess
import sys

LINK = re.compile(r'(?<!!)\[[^\]]*\]\(([^)\s]+)\)')
CODE = re.compile(r'`([^`\n]+)`')
SEGMENT = r'[\w.@-]+'
PATH = re.compile(rf'^\.{{0,2}}/?{SEGMENT}(?:/{SEGMENT})*(?:#[\w.$:-]+)?$')
WHOLE = re.compile(rf'^(\.{{0,2}}/?{SEGMENT}(?:/{SEGMENT})*\.\w+)#(\S.*)$')
RUN = re.compile(r'\b(?:npm|pnpm|yarn)\s+run\s+([\w:.-]+)')
SHORT = re.compile(r'\b(?:pnpm|yarn)\s+([\w:.-]+)')
BUILTIN = {'add', 'audit', 'bin', 'cache', 'config', 'create', 'dedupe', 'dlx', 'env', 'exec', 'fetch',
           'i', 'import', 'info', 'init', 'install', 'link', 'list', 'ls', 'outdated', 'pack', 'patch',
           'prune', 'publish', 'rebuild', 'remove', 'rm', 'root', 'run', 'setup', 'store', 'unlink',
           'up', 'update', 'upgrade', 'why', 'workspace', 'workspaces'}
SKIP = re.compile(r'[<>*{}$~]|^[a-z]+:')
SHELL = {'', 'sh', 'bash', 'zsh', 'shell', 'console'}


def git(root, *args):
    return subprocess.run(['git', *args], cwd=root, text=True, capture_output=True).stdout


def known_firsts(root):
    """First path segments that exist now or existed in history."""
    names = git(root, 'ls-files').splitlines()
    names += git(root, 'log', '--all', '--format=', '--name-only', '--diff-filter=D').splitlines()
    return {name.split('/')[0] for name in names if name}


def slug(heading):
    text = re.sub(r'[^\w\s-]', '', heading.strip().lower())
    return re.sub(r'\s', '-', text)


def headings(path):
    return {slug(line.lstrip('#')) for line in path.read_text(errors='replace').splitlines()
            if line.startswith('#')}


def scripts(root):
    path = root / 'package.json'
    if not path.is_file():
        return None
    try:
        return set(json.loads(path.read_text()).get('scripts', {}))
    except ValueError:
        return set()


def target_error(root, doc, ref):
    path, _, symbol = ref.partition('#')
    candidates = [doc.parent / path, root / path] if path else [doc]
    found = next((c for c in candidates if c.exists()), None)
    if found is None:
        return f'missing file {path}'
    if not symbol or found.is_dir():
        return None
    if found.suffix.lower() in {'.md', '.markdown'}:
        return None if symbol.lower() in headings(found) else f'missing heading #{symbol} in {path or doc.name}'
    text = found.read_text(errors='replace')
    pattern = r'(?<![\w$])' + re.escape(symbol) + r'(?![\w$])'
    return None if re.search(pattern, text) else f'missing symbol {symbol} in {path}'


def code_refs(span, firsts, doc_root):
    whole = WHOLE.match(span.strip())
    if whole and not SKIP.search(whole.group(1)):
        return [whole.group(1) + '#' + whole.group(2).strip()]
    refs = []
    for token in span.split():
        token = token.strip('"\'(),;')
        if not PATH.match(token) or not re.search(r'[A-Za-z0-9]', token) or (
                '/' not in token.split('#')[0] and '#' not in token and '.' not in token):
            continue
        path = token.split('#')[0]
        path = path[2:] if path.startswith('./') else path
        first = '..' if path.startswith('../') else path.split('/')[0]
        if first == '..' or first in firsts or (doc_root / first).exists():
            refs.append(token)
    return refs


def script_errors(span, known):
    if known is None:
        return []
    names = RUN.findall(span) + [name for name in SHORT.findall(span) if name not in BUILTIN]
    return [f'missing package script {name}' for name in names if name not in known]


def check(root, doc, firsts):
    problems = []
    known = scripts(root)
    fence = None
    for number, line in enumerate(doc.read_text(errors='replace').splitlines(), 1):
        stripped = line.lstrip()
        if stripped.startswith(('```', '~~~')):
            fence = None if fence is not None else stripped[3:].strip().lower()
            continue
        if fence is not None:
            spans, links = ([line] if fence in SHELL else []), []
        else:
            spans, links = CODE.findall(line), [m.group(1) for m in LINK.finditer(line)]
        refs = links + [ref for span in spans for ref in code_refs(span, firsts, doc.parent)]
        errors = [error for span in spans for error in script_errors(span, known)]
        for ref in refs:
            if SKIP.search(ref.split('#')[0]) or ref.startswith(('/', 'mailto:')) or ref.endswith('/'):
                continue
            error = target_error(root, doc, ref)
            if error:
                errors.append(error)
        problems += [f'{doc}:{number}: {error}' for error in errors]
    return problems


def default_docs(root):
    docs = [root / name for name in ('AGENTS.md', 'GLOSSARY.md') if (root / name).is_file()]
    if (root / 'docs').is_dir():
        docs += sorted(p for p in (root / 'docs').rglob('*.md') if 'work' != p.relative_to(root / 'docs').parts[0])
    return docs


def main(args):
    root = Path(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip())
    if args:
        docs = []
        for name in args:
            path = root / name
            if path.is_dir():
                docs += sorted(path.rglob('*.md'))
            elif path.is_file():
                docs.append(path)
            else:
                print(f'check_refs: no such document {name}', file=sys.stderr)
                return 1
    else:
        docs = default_docs(root)
    firsts = known_firsts(root)
    problems = [p for doc in docs for p in check(root, doc, firsts)]
    for problem in problems:
        print(problem.replace(str(root) + '/', ''), file=sys.stderr)
    print(f'{"FAIL" if problems else "PASS"}: check_refs ({len(docs)} docs, {len(problems)} broken references)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
