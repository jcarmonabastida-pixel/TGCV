import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

export function verifyAdmission(spec, readBlob) {
  if (!/^[a-f0-9]{40}$/.test(spec.editorial_commit)) throw new Error('Invalid revision');
  const seen = new Set();
  return spec.entries.map((entry) => {
    if (!entry.path.startsWith('05_ASSETS/TRANSFORMATIONAL_VALUE/') ||
        entry.path.split('/').some((part) => !part || part === '..' || part === '.') ||
        /[\\\x00-\x1f]/.test(entry.path) || seen.has(entry.path)) {
      throw new Error('Invalid or duplicate source path: ' + entry.path);
    }
    seen.add(entry.path);
    const bytes = readBlob(spec.editorial_commit, entry.path);
    const blob = createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex');
    if (blob !== entry.blob || bytes.length !== entry.bytes) throw new Error('Source identity mismatch: ' + entry.path);
    return { ...entry, sha256: createHash('sha256').update(bytes).digest('hex') };
  });
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const spec = JSON.parse(readFileSync(new URL('./admission.json', import.meta.url), 'utf8'));
  const entries = verifyAdmission(spec, (revision, path) =>
    execFileSync('git', ['cat-file', 'blob', revision + ':' + path], { maxBuffer: 16 * 1024 * 1024 }),
  );
  console.log(JSON.stringify({ editorial_commit: spec.editorial_commit, entries }, null, 2));
}
