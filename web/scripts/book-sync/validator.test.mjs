import { test } from 'node:test';
import assert from 'node:assert/strict';
import { validateCandidate } from './validator.mjs';
import { sha256 } from './assets.mjs';
test('integrity and fail closed', () => {
  const bytes = Buffer.from('original');
  const entries = [{output_path:'web/a',output_sha256:sha256(bytes)}];
  assert.equal(validateCandidate(entries,new Map([['web/a',bytes]])).status,'PASS');
  assert.equal(validateCandidate(entries,new Map()).status,'STOP');
  assert.equal(validateCandidate(entries,new Map([['web/a',bytes]]),['missing']).status,'STOP');
});
