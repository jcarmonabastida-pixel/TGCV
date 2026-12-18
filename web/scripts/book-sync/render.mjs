import { parseEditorial, editorialTitle } from './parser.mjs';
import { linkNodes, transformDocument } from './transformer.mjs';

export function renderManuscript(doc, original, dispositions) {
  const parsed = parseEditorial(original);
  const nodes = linkNodes(parsed.tree);
  if (nodes.length !== dispositions.length) throw new Error('Reference inventory mismatch: '+doc.path);
  const edits = [];
  for (const [i,node] of nodes.entries()) {
    const ref = dispositions[i];
    if (node.url !== ref.target) throw new Error('Reference order mismatch');
    if (ref.status === 'external') continue;
    const start = node.position.start.offset, end = node.position.end.offset;
    const raw = doc.body.slice(start,end);
    if (ref.status === 'narrative_preserved') {
      if (node.type !== 'link') throw new Error('Unsupported narrative node');
      const suffix = raw.lastIndexOf('](');
      if (!raw.startsWith('[') || suffix < 1 || !raw.endsWith(')')) throw new Error('Unsupported narrative syntax');
      edits.push({start,end,replacement:raw.slice(1,suffix)});
    } else if (ref.status === 'resolved') {
      const index = raw.lastIndexOf(node.url);
      if (index < 0 || !ref.href?.startsWith('/')) throw new Error('Unsupported link syntax: '+raw);
      edits.push({start:start+index,end:start+index+node.url.length,replacement:ref.href});
    } else throw new Error('Unresolved reference: '+ref.target);
  }
  return transformDocument(doc,{title:(/^TV-CH-\d+$/.test(doc.metadata.content_id)?Number(doc.metadata.content_id.slice(-2))+'. ':'')+editorialTitle({...doc,tree:parsed.tree}),edits});
}

export function renderBibliography(source) {
  const title = source.lang === 'es' ? 'Referencias y lecturas adicionales' : 'References and further reading';
  const heading = source.lang === 'es' ? 'Referencias del capítulo 6' : 'Chapter 6 references';
  const entries = source.chapter.entries.map(e => {
    if (e.registry_ids.length !== 1 || !/^TV-REF-\d+$/.test(e.registry_ids[0])) throw new Error('Invalid bibliography identity');
    return '<a id="'+e.registry_ids[0].toLowerCase()+'" data-book-entry="references"></a>\n\n'+e.citation;
  });
  // The registry is an internal editorial artifact, not a public destination.
  const appendix = source.appendix.body.replace(/^\s*# [^\n]+\n/,'')
    .replaceAll('[references/references.yml](../../../references/references.yml)', 'references/references.yml')
    .replace(/<a id="(tv-ref-\d+)"><\/a>/g, '<a id="$1" data-book-entry="references"></a>');
  return '---\ntitle: '+JSON.stringify(title)+'\n---\n\n'+appendix+'\n\n## '+heading+'\n\n'+entries.join('\n\n')+'\n';
}
