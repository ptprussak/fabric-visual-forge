import { cpSync, mkdtempSync, renameSync, rmSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

// Compile into a temporary directory so a failed build preserves the last preview.
const compiler = fileURLToPath(import.meta.resolve('typescript/bin/tsc'));
const output = mkdtempSync('.build-');
try {
  execFileSync(process.execPath, [compiler, '-p', 'tsconfig.json', '--outDir', output], {
    stdio: 'inherit',
  });
  cpSync('public', output, { recursive: true });
  rmSync('dist', { recursive: true, force: true });
  renameSync(output, 'dist');
  console.log('Built static frontend: dist/');
} finally {
  rmSync(output, { recursive: true, force: true });
}
