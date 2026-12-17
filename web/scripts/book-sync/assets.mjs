import { createHash } from 'node:crypto';

export function sha256(bytes) {
  return createHash('sha256').update(bytes).digest('hex');
}
export function originalAsset(entry, bytes) {
  const match = /\/assets\/diagrams\/(TV-DIA-\d+)\/source\/([^/]+\.(es|en)\.svg)$/.exec(entry.path);
  if (!match) throw new Error('Unrecognized SVG identity');
  if (sha256(bytes) !== entry.sha256) throw new Error('Asset integrity mismatch');
  // Original bytes only. Theme variants require a separate validated SVG transform.
  return { content_id: match[1], language: match[3], source_path: entry.path,
    output_path: 'web/public/assets/book/' + match[1] + '/' + match[2],
    source_sha256: entry.sha256, output_sha256: entry.sha256, bytes };
}
