import test from 'node:test';
import assert from 'node:assert/strict';
import { createMarkdownProcessor } from '@astrojs/markdown-remark';
import { parse } from 'parse5';

import {
  rehypeBookAnchorFidelity
} from '../../book-anchor-fidelity.mjs';

async function render(markdown) {
  const processor = await createMarkdownProcessor({
    rehypePlugins: [rehypeBookAnchorFidelity]
  });

  const result = await processor.render(markdown);
  const ids = new Map();
  const anchors = new Set();

  function walk(node) {
    const attrs = Object.fromEntries(
      (node.attrs ?? []).map(a => [a.name, a.value])
    );

    if (attrs.id) {
      ids.set(attrs.id, (ids.get(attrs.id) ?? 0) + 1);
    }

    if (attrs['data-book-entry'] === 'glossary') {
      anchors.add(attrs.id);
    }

    for (const child of node.childNodes ?? []) {
      walk(child);
    }
  }

  walk(parse(result.code));

  for (const [id, count] of ids) {
    assert.equal(count, 1, 'Duplicate ID: ' + id);
  }

  for (const heading of result.metadata.headings) {
    assert.equal(
      ids.get(heading.slug),
      1,
      'Invalid heading target: ' + heading.slug
    );
  }

  return { ids, anchors };
}

test('EN: canonical anchor survives heading collision', async () => {
  const result = await render(`
<a id="action" data-book-entry="glossary"></a>

## Action

Definition.
`);

  assert.ok(result.anchors.has('action'));
  assert.ok(result.ids.has('book-heading-action'));
});

test('ES: non-colliding heading remains unchanged', async () => {
  const result = await render(`
<a id="action" data-book-entry="glossary"></a>

## Acción

Definición.
`);

  assert.ok(result.anchors.has('action'));
  assert.ok(result.ids.has('acción'));
  assert.ok(!result.ids.has('book-heading-action'));
});

test('Unrelated documents retain their heading IDs', async () => {
  const result = await render(`
## Action

## Transformation
`);

  assert.ok(result.ids.has('action'));
  assert.ok(result.ids.has('transformation'));
  assert.equal(result.anchors.size, 0);
});

test('Multiple canonical anchors remain unique', async () => {
  const result = await render(`
<a id="action" data-book-entry="glossary"></a>

## Action

<a id="transformation" data-book-entry="glossary"></a>

## Transformation

## Other heading
`);

  assert.equal(result.anchors.size, 2);
  assert.ok(result.ids.has('book-heading-action'));
  assert.ok(result.ids.has('book-heading-transformation'));
  assert.ok(result.ids.has('other-heading'));
});

test('Generated replacement avoids existing heading IDs', async () => {
  const result = await render(`
## Book heading action

<a id="action" data-book-entry="glossary"></a>

## Action
`);

  assert.ok(result.anchors.has('action'));
  assert.ok(result.ids.has('book-heading-action'));
  assert.ok(result.ids.has('book-heading-action-2'));
});
