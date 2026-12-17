import { sha256 } from './assets.mjs';
export function validateCandidate(entries, outputs, unresolved = []) {
  const errors = [];
  const paths = new Set(), relations = new Set();
  for (const entry of entries) {
    const key = JSON.stringify([entry.source_path,entry.output_path]);
    if (relations.has(key)) errors.push('Duplicate: ' + entry.output_path);
    relations.add(key);
    paths.add(entry.output_path);
    const bytes = outputs.get(entry.output_path);
    if (!bytes || sha256(bytes) !== entry.output_sha256) errors.push('Integrity: ' + entry.output_path);
  }
  for (const path of outputs.keys()) if (!paths.has(path)) errors.push('Unregistered: ' + path);
  for (const ref of unresolved) errors.push('Unresolved: ' + ref);
  if (!entries.length) errors.push('Empty candidate');
  return { status: errors.length ? 'STOP' : 'PASS', errors };
}
