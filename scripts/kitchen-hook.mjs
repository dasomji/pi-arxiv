import { spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, symlinkSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { resolve } from 'node:path';
const root = process.cwd();
const snapshot = mkdtempSync(resolve(tmpdir(), 'kitchen-index-'));
function git(args, cwd = root) {
  const result = spawnSync('git', args, { cwd, encoding: 'utf8' });
  if (result.status !== 0) throw new Error(result.stderr || 'Git snapshot failed');
  return result.stdout.trim();
}
let status = 1;
try {
  for (const file of ['package.json', 'package-lock.json']) {
    const staged = git(['show', `:${file}`]);
    if (readFileSync(resolve(root, file), 'utf8').trim() !== staged) {
      throw new Error(`Stage or restore ${file} before checking installed dependencies`);
    }
  }
  git(['checkout-index', '--all', `--prefix=${snapshot}/`]);
  symlinkSync(resolve(root, 'node_modules'), resolve(snapshot, 'node_modules'), 'dir');
  git(['init', '--quiet'], snapshot);
  git(['add', '.'], snapshot);
  const result = spawnSync('npm', ['run', '--silent', 'check:fast'], {
    cwd: snapshot,
    env: { ...process.env, KITCHEN_LOG_DIR: resolve(root, '.kitchen/logs') },
    stdio: 'inherit',
  });
  status = result.status ?? 1;
} catch (error) {
  console.error(error.message);
} finally {
  rmSync(snapshot, { recursive: true, force: true });
}
process.exitCode = status;
