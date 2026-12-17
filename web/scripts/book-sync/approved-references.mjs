export function applyApprovedReferences(catalog, decision, bibliography, research, spec) {
  if (decision.id !== 'DEC-WEB-PT2.4-REF-001' || decision.status !== 'accepted') throw new Error('Missing reference approval');
  if ([bibliography,research].some(x => x.editorial_commit !== spec.editorial_commit)) throw new Error('Stale reference mapping');
  for (const s of bibliography.sources) {
    const anchors = [...s.appendix.body.matchAll(/<a id="(tv-ref-\d+)"><\/a>/gi)].map(m=>m[1]);
    if (anchors.length !== 17 || new Set(anchors).size !== 17 || s.chapter.entries.length !== 18 || s.chapter.entries.some(e=>e.registry_ids.length!==1)) throw new Error('Incomplete bibliography mapping');
    catalog.set(s.appendix.path,{route:(s.lang==='en'?'/en':'')+'/library/book/references/',anchors});
  }
  if (research.entries.length !== 20) throw new Error('Incomplete research mapping');
  const mappings = new Map();
  for (const e of research.entries) {
    const key = e.language+'|'+e.source+'|'+e.target;
    if (mappings.has(key) || e.treatment !== 'narrative_preserved') throw new Error('Invalid research mapping');
    mappings.set(key,e);
  }
  return mappings;
}
export function approvedResearchDisposition(doc, ref, mappings) {
  const source = doc.metadata.content_id === 'TV-P1-SYN' ? 'synthesis' : 'chapter-'+doc.metadata.content_id.replace('TV-CH-','');
  const e = mappings.get(doc.metadata.language+'|'+source+'|'+ref.target);
  return e ? {status:'narrative_preserved',target:ref.target,complementary_route:e.public_route,approval_ref:'DEC-WEB-PT2.4-REF-001'} : null;
}
