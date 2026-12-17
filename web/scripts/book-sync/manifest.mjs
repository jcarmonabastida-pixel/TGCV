import { sha256 } from './assets.mjs';

export function makeManifest({ editorialCommit, technicalCommit, rulesVersion, scope, authorizationRef, entries }) {
  for (const sha of [editorialCommit, technicalCommit]) if (!/^[a-f0-9]{40}$/.test(sha)) throw new Error('Invalid commit');
  if (![rulesVersion, scope, authorizationRef].every(x => typeof x === 'string' && x.length)) throw new Error('Missing manifest provenance');
  const outputs = new Map(), relations = new Set();
  const normalized = entries.map(({ bytes, ...entry }) => {
    if (!entry.output_path?.startsWith('web/') || entry.output_path.split('/').includes('..')) throw new Error('Invalid or duplicate output');
    const key = JSON.stringify([entry.source_path,entry.output_path]);
    if (relations.has(key)) throw new Error('Duplicate source-output relation');
    relations.add(key);
    if (outputs.has(entry.output_path) && outputs.get(entry.output_path) !== entry.output_sha256) throw new Error('Conflicting output hashes');
    outputs.set(entry.output_path,entry.output_sha256);
    if (!/^[a-f0-9]{64}$/.test(entry.source_sha256)) throw new Error('Invalid source hash');
    if (sha256(bytes) !== entry.output_sha256) throw new Error('Output hash mismatch');
    return { ...entry, dependencies: [...new Set(entry.dependencies ?? [])].sort(), transformations: entry.transformations ?? [] };
  }).sort((a,b) => a.output_path < b.output_path ? -1 : a.output_path > b.output_path ? 1 : a.source_path < b.source_path ? -1 : a.source_path > b.source_path ? 1 : 0);
  return { schema_version: '0.1', editorial_commit: editorialCommit, technical_commit: technicalCommit,
    rules_version: rulesVersion, scope, authorization_ref: authorizationRef, entries: normalized };
}
