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
