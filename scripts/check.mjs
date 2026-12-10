import { spawnSync } from 'node:child_process';
import { closeSync, existsSync, mkdirSync, openSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
const mode = process.argv[2];
if (!['fast', 'full'].includes(mode)) throw new Error('Expected fast or full');
const started = Date.now();
const logDir = resolve(process.env.KITCHEN_LOG_DIR || '.kitchen/logs');
mkdirSync(logDir, { recursive: true });
const log = resolve(logDir, `check-${mode}-${Date.now()}-${process.pid}.log`);
const fd = openSync(log, 'w');
let ok = true;
function run(command, args) {
  const result = spawnSync(command, args, { stdio: ['ignore', fd, fd] });
  if (result.error || result.status !== 0) ok = false;
}
const files = spawnSync('git', ['ls-files', '-z', '--cached', '--others', '--exclude-standard'], {
  encoding: 'utf8',
});
if (files.status !== 0) throw new Error('Cannot enumerate repository files');
const tracked = [...new Set(files.stdout.split('\0').filter((file) => file && existsSync(file)))];
let selected = tracked;
if (mode === 'fast') {
  const diff = spawnSync('git', ['diff', '--name-only', '-z', 'HEAD'], { encoding: 'utf8' });
  const untracked = spawnSync('git', ['ls-files', '-z', '--others', '--exclude-standard'], {
    encoding: 'utf8',
  });
  const changed = new Set((diff.stdout + untracked.stdout).split('\0').filter(Boolean));
  if (changed.size) selected = tracked.filter((file) => changed.has(file));
}
const formatted = selected.filter((file) => /\.(?:[cm]?js|tsx?|json|md|ya?ml)$/.test(file));
if (formatted.length)
  run('node', [
    'node_modules/prettier/bin/prettier.cjs',
    '--check',
    '--ignore-unknown',
    ...formatted,
  ]);
const linted = selected.filter((file) => /\.(?:[cm]?js|tsx?)$/.test(file));
if (linted.length) run('node', ['node_modules/eslint/bin/eslint.js', ...linted]);
const pkg = JSON.parse(readFileSync('package.json', 'utf8'));
run('npm', ['run', 'typecheck']);
for (const name of pkg.kitchen.tests) run('npm', ['run', name]);
run('python3', ['scripts/check_refs.py']);
run('python3', ['scripts/check_refs.py', 'README.md']);
if (mode === 'full') run('npm', ['pack', '--dry-run']);
closeSync(fd);
console.log(
  `${ok ? 'PASS' : 'FAIL'}: check:${mode} (${((Date.now() - started) / 1000).toFixed(1)}s); log: ${log}`,
);
process.exitCode = ok ? 0 : 1;
