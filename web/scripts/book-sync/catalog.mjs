import { posix } from 'node:path';

export function buildCatalog(docs, assets) {
  const catalog = new Map(assets.map(a => [a.source_path, {route: '/' + a.output_path.replace('web/public/', ''), anchors: []}]));
  const terms = new Map();
  for (const doc of docs) {
    const id = doc.metadata.content_id;
    if (!/^TV-TERM-\d+$/.test(id)) continue;
    const pair = terms.get(id) ?? {};
    if (pair[doc.metadata.language]) throw new Error('Duplicate glossary language: ' + id);
    pair[doc.metadata.language] = doc;
    terms.set(id, pair);
  }
  for (const [id, pair] of terms) {
    if (!pair.es || !pair.en) throw new Error('Missing glossary pair: ' + id);
    const anchor = posix.basename(pair.en.path, '.md').toLowerCase();
    for (const lang of ['es','en']) {
      const doc = pair[lang];
      if (doc.metadata.status !== 'approved') throw new Error('Unapproved glossary term: ' + id);
      catalog.set(doc.path, {route: (lang === 'en' ? '/en' : '') + '/library/book/glossary/', defaultAnchor: anchor, anchors: [anchor]});
    }
  }
  for (const doc of docs) {
    const prefix = doc.metadata.language === 'en' ? '/en' : '';
    const chapter = /^TV-CH-(\d+)$/.exec(doc.metadata.content_id);
    const route = chapter ? prefix + '/library/book/part-01/ch-' + chapter[1] + '/' :
      doc.metadata.content_id === 'TV-P1-SYN' ? prefix + '/library/book/part-01/synthesis/' : null;
    if (route) catalog.set(doc.path, {route, anchors: doc.anchors});
  }
  return catalog;
}
