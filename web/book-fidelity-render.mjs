import { readFileSync } from 'node:fs';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';

function* walk(node) {
  yield node;
  for (const child of node.children ?? []) {
    yield* walk(child);
  }
}

function source(file) {
  const path = String(file.path ?? '')
    .replaceAll('\\', '/');

  if (!/\/src\/content\/docs\/(?:en\/)?library\/book\//.test(path)) {
    return null;
  }

  const raw = readFileSync(path, 'utf8');
  return raw.replace(
    /^---\r?\n[\s\S]*?\r?\n---\r?\n/, ''
  );
}

function originalTree(file) {
  const raw = source(file);
  if (raw === null) return null;

  return unified()
    .use(remarkParse)
    .use(remarkGfm)
    .use(remarkMath)
    .parse(raw);
}

export function remarkBookFidelity() {
  return (tree, file) => {
    if (source(file) === null) return;

    const children = tree.children ?? [];

    for (let i = 0; i < children.length - 1; i++) {
      const anchor = children[i];
      const heading = children[i + 1];

      if (anchor.type !== 'html') continue;

      const match = /^<a id="([^"]+)" data-book-entry="glossary"><\/a>$/
        .exec(anchor.value.trim());

      if (!match || heading.type !== 'heading'
          || heading.depth !== 2) continue;

      heading.data ??= {};
      heading.data.hProperties ??= {};
      heading.data.hProperties.id =
        'book-heading-' + match[1];
    }
  };
}

export function rehypeBookFidelity() {
  return (tree, file) => {
    const original = originalTree(file);
    if (!original) return;

    const expected = [...walk(original)];
    const rendered = [...walk(tree)];

    // SP2-IE4-COR-002:
    // Preserve canonical glossary anchors and prevent
    // automatic heading IDs from duplicating them.
    const canonical = new Set();

    for (const node of expected) {
      if (node.type !== 'html') continue;

      const match = /^<a id="([^"]+)" data-book-entry="glossary"><\/a>$/
        .exec(node.value.trim());

      if (match) canonical.add(match[1]);
    }

    const occupied = new Set(
      rendered.map(n => n.properties?.id)
        .filter(Boolean)
    );

    for (const node of rendered) {
      if (node.tagName !== 'h2') continue;

      const id = node.properties?.id;
      if (!canonical.has(id)) continue;

      let replacement = 'book-heading-' + id;
      let suffix = 2;

      while (occupied.has(replacement) ||
             canonical.has(replacement)) {
        replacement = 'book-heading-' + id +
          '-' + suffix++;
      }

      node.properties.id = replacement;
      occupied.add(replacement);
    }


    const images = expected.filter(n =>
      n.type === 'image' &&
      n.url.startsWith('/assets/book/')
    );

    const actualImages = rendered.filter(n =>
      n.tagName === 'img' &&
      String(n.properties?.src ?? '')
        .startsWith('/assets/book/')
    );

    if (images.length !== actualImages.length) {
      throw new Error('Book image count mismatch');
    }

    for (let i = 0; i < images.length; i++) {
      const img = actualImages[i];
      if (img.properties.src !== images[i].url) {
        throw new Error('Book image order mismatch');
      }
      img.properties.alt = images[i].alt;
    }

    const tables = expected.filter(n =>
      n.type === 'table'
    );

    const actualTables = rendered.filter(n =>
      n.tagName === 'table'
    );

    if (tables.length !== actualTables.length) {
      throw new Error('Book table count mismatch');
    }

    const plain = n =>
      typeof n.value === 'string'
        ? n.value
        : (n.children ?? []).map(plain).join('');

    for (let i = 0; i < tables.length; i++) {
      const cells = [...walk(tables[i])].filter(n =>
        n.type === 'tableCell'
      );

      const actualCells = [...walk(actualTables[i])]
        .filter(n => ['td', 'th'].includes(n.tagName));

      if (cells.length !== actualCells.length) {
        throw new Error('Book table cell count mismatch');
      }

      for (let j = 0; j < cells.length; j++) {
        const wanted = plain(cells[j]);
        const texts = [...walk(actualCells[j])]
          .filter(n => n.type === 'text');

        const actual = texts.map(n => n.value).join('');

        if (actual === wanted ||
            actual.length !== wanted.length) continue;

        // Only restore straight apostrophes when all
        // other characters match exactly.
        const compatible = [...actual].length ===
          [...wanted].length &&
          [...actual].every((c, k) =>
            c === [...wanted][k] ||
            (c === '\u2019' && [...wanted][k] === "'")
          );

        if (!compatible) continue;

        let offset = 0;
        for (const node of texts) {
          const length = node.value.length;
          node.value = wanted.slice(
            offset, offset + length
          );
          offset += length;
        }
      }
    }
  };
}
