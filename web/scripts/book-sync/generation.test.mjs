import { test } from 'node:test';
import assert from 'node:assert/strict';
import { transformDocument } from './transformer.mjs';
import { originalAsset, sha256 } from './assets.mjs';
import { makeManifest } from './manifest.mjs';

test('preserves body and inserts stable section anchor', () => {
  const body = '## 1.1. Sistema\n\nTexto $x$.\n';
  const output = transformDocument({body, sections:[{offset:0, anchor:'section-1-1'}]}, {title:'Sistema'});
  assert.ok(output.endsWith(body));
  assert.ok(output.includes('<a id="section-1-1"></a>'));
});
test('rejects overlapping edits', () => {
  assert.throws(() => transformDocument({body:'abcdef',sections:[]}, {title:'X', edits:[{start:1,end:4,replacement:'x'},{start:3,end:5,replacement:'y'}]}), /overlapping/);
});
test('preserves asset bytes and deterministic manifest', () => {
  const bytes = Buffer.from('<svg/>');
  const entry = originalAsset({path:'05_ASSETS/TRANSFORMATIONAL_VALUE/assets/diagrams/TV-DIA-001/source/example.es.svg',sha256:sha256(bytes)},bytes);
  const input = {editorialCommit:'a'.repeat(40),technicalCommit:'b'.repeat(40),rulesVersion:'0.1',scope:'Part I',authorizationRef:'PT2.4',entries:[{...entry,permission_ref:'PT2.4'}]};
  assert.deepEqual(makeManifest(input),makeManifest(input));
  assert.equal(entry.source_sha256,entry.output_sha256);
});
