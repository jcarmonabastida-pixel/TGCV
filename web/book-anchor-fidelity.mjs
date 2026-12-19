
import {
  rehypeHeadingIds
} from '@astrojs/markdown-remark';

function* walk(node) {
  yield node;
  for (const child of node.children ?? []) {
    yield* walk(child);
  }
}

export function rehypeBookAnchorFidelity() {
  const generateIds = rehypeHeadingIds();

  return function (tree, file) {
    const nodes = [...walk(tree)];
    const reserved = new Set();

    for (const node of nodes) {
      if (node.type === 'raw') {
        const matches = node.value.matchAll(
          /<a\s+id="([^"]+)"\s+data-book-entry="glossary"/g
        );

        for (const match of matches) {
          reserved.add(match[1]);
        }
      }

      if (
        node.tagName === 'a' &&
        node.properties?.dataBookEntry === 'glossary'
      ) {
        reserved.add(node.properties.id);
      }
    }

    if (!reserved.size) return;

    generateIds(tree, file);

    const occupied = new Set(reserved);

    for (const node of nodes) {
      if (typeof node.properties?.id === 'string') {
        occupied.add(node.properties.id);
      }
    }

    let corrected = 0;

    for (const node of nodes) {
      if (!/^h[1-6]$/.test(node.tagName ?? '')) {
        continue;
      }

      const id = node.properties?.id;

      if (!reserved.has(id)) continue;

      const base = 'book-heading-' + id;
      let next = base;
      let suffix = 2;

      while (occupied.has(next)) {
        next = base + '-' + suffix++;
      }

      node.properties.id = next;
      occupied.add(next);
      corrected++;
    }

    // Refresh Astro heading metadata for the TOC.
    generateIds(tree, file);

    console.log(
      '[IE4-ANCHORS] reserved=' + reserved.size +
      ' corrected=' + corrected
    );
  };
}
