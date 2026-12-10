import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';
const hook = execFileSync(
  'git',
  ['rev-parse', '--path-format=absolute', '--git-path', 'hooks/pre-commit'],
  { encoding: 'utf8' },
).trim();
const marker = '# kitchen staged snapshot';
if (existsSync(hook) && !readFileSync(hook, 'utf8').includes(marker)) {
  if (existsSync(`${hook}.before-kitchen`))
    throw new Error('Existing hook backup needs manual reconciliation');
  renameSync(hook, `${hook}.before-kitchen`);
}
mkdirSync(dirname(hook), { recursive: true });
writeFileSync(
  hook,
  `#!/bin/sh
${marker}
set -eu
if [ -x "$0.before-kitchen" ]; then "$0.before-kitchen" "$@"; fi
cd "$(git rev-parse --show-toplevel)"
exec node scripts/kitchen-hook.mjs
`,
  { mode: 0o755 },
);
console.log('PASS: hooks installed; any existing pre-commit is chained');
