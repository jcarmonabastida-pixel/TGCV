import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { verifyAdmission } from './admission.mjs';

const bytes = Buffer.from('approved');
const entry = { path: '05_ASSETS/TRANSFORMATIONAL_VALUE/book/test.md', bytes: bytes.length,
  blob: createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex') };
const spec = { editorial_commit: 'a'.repeat(40), entries: [entry] };
test('verifies exact bytes and returns SHA256', () => {
  assert.equal(verifyAdmission(spec, () => bytes)[0].sha256, createHash('sha256').update(bytes).digest('hex'));
});
test('rejects altered source', () => {
  assert.throws(() => verifyAdmission(spec, () => Buffer.from('modified')), /identity mismatch/);
});
test('rejects duplicate and traversal', () => {
  assert.throws(() => verifyAdmission({ ...spec, entries: [entry, entry] }, () => bytes), /duplicate/);
  assert.throws(() => verifyAdmission({ ...spec, entries: [{ ...entry, path: '05_ASSETS/TRANSFORMATIONAL_VALUE/../test' }] }, () => bytes), /Invalid/);
});
