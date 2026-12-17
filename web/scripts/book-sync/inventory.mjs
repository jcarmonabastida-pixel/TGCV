import { parseEditorial, walk, plainText } from './parser.mjs';

export function inventoryDocument(path, source) {
  const { metadata, body, tree } = parseEditorial(source);
  const sections = [], references = [], explicitAnchors = [];
  for (const node of walk(tree)) {
    if (node.type === 'heading' && node.depth === 2) {
      const title = plainText(node);
      const number = /^(\d+)\.(\d+)(?:\.|\s)/.exec(title);
      if (number) sections.push({ title, anchor: 'section-' + number[1] + '-' + number[2], offset: node.position.start.offset });
    }
    if (['link', 'image', 'definition'].includes(node.type)) references.push({ type: node.type, target: node.url, offset: node.position.start.offset });
    if (node.type === 'html') for (const match of node.value.matchAll(/\bid=["']([^"']+)["']/g)) explicitAnchors.push(match[1]);
  }
  const anchors = [...sections.map(s => s.anchor), ...explicitAnchors];
  if (new Set(anchors).size !== anchors.length) throw new Error('Duplicate anchor: ' + path);
  return { path, metadata, body, sections, references, anchors };
}
