import { test } from 'node:test';
import assert from 'node:assert/strict';
import { inventoryDocument } from './inventory.mjs';
import { resolveReference } from './resolver.mjs';
const path = '05_ASSETS/TRANSFORMATIONAL_VALUE/book/es/ch.md';
test('numbered headings, math and links', () => {
  const source = '---\ncontent_id: TV-CH-01\nlanguage: es\n---\n## 1.1. Sistema\n\n$x$ [ref](#ref-a)\n\n<a id="ref-a"></a>\n';
  const doc = inventoryDocument(path, source);
  assert.deepEqual(doc.anchors, ['section-1-1', 'ref-a']);
  assert.equal(doc.references[0].target, '#ref-a');
  assert.equal(resolveReference(path, '#ref-a', new Map([[path, {route:'/library/book/ch/', anchors:doc.anchors}]])).href, '/library/book/ch/#ref-a');
});
test('unmapped and unsafe references do not resolve', () => {
  assert.equal(resolveReference(path, 'missing.md', new Map()).status, 'pending_review');
  assert.equal(resolveReference(path, 'javascript:alert(1)', new Map()).status, 'unauthorized');
});

import { editorialTitle, parseEditorial } from './parser.mjs';
test('approved synthesis uses its unique original H1', () => {
  const doc = parseEditorial('---\ncontent_id: TV-P1-SYN\ncontent_type: synthesis\nlanguage: en\n---\n# Original title\n');
  assert.equal(editorialTitle(doc), 'Original title');
  assert.throws(() => editorialTitle({...doc, metadata:{...doc.metadata,content_id:'TV-CH-01'}}), /Missing approved title/);
});
