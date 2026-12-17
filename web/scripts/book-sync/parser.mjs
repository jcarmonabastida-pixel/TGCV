import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkMath from 'remark-math';
import { parse } from 'yaml';

export function parseEditorial(source) {
  const match = /^---\r?\n([\s\S]*?)\r?\n---\r?\n/.exec(source);
  if (!match) throw new Error('Missing editorial frontmatter');
  const metadata = parse(match[1], { uniqueKeys: true });
  if (!metadata?.content_id || !['es', 'en'].includes(metadata.language)) throw new Error('Invalid editorial identity');
  const body = source.slice(match[0].length);
  const tree = unified().use(remarkParse).use(remarkMath).parse(body);
  return { metadata, body, tree };
}
export function* walk(node) {
  yield node;
  for (const child of node.children ?? []) yield* walk(child);
}
export function plainText(node) {
  return typeof node.value === 'string' ? node.value : (node.children ?? []).map(plainText).join('');
}

export function editorialTitle(doc) {
  const title = doc.metadata.title;
  if (typeof title === 'string' && title.trim()) return title;
  if (doc.metadata.content_id === 'TV-P1-SYN' && doc.metadata.content_type === 'synthesis' && title == null) {
    const headings = [...walk(doc.tree)].filter(n => n.type === 'heading' && n.depth === 1);
    if (headings.length === 1 && plainText(headings[0]).trim()) return plainText(headings[0]);
  }
  throw new Error('Missing approved title: ' + doc.path);
}
