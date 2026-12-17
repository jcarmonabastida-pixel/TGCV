import { sha256 } from './assets.mjs';
export function provenanceEntries(generated, docs, assets, blobs, bibliography, readOriginal) {
  const sources=new Map();
  for(const d of docs) sources.set(d.path,{content_id:d.metadata.content_id,language:d.metadata.language,source_sha256:sha256(blobs.get(d.path))});
  for(const a of assets) sources.set(a.source_path,{content_id:a.content_id,language:a.language,source_sha256:a.source_sha256});
  for(const s of bibliography.sources) {
    const bytes=readOriginal(s.appendix.path,s.appendix.blob);
    sources.set(s.appendix.path,{content_id:'TV-BM-06',language:s.lang,source_sha256:sha256(bytes)});
  }
  return generated.relations.flatMap(r=>r.source_paths.map(path=>{
    const source=sources.get(path);
    if(!source) throw new Error('Unregistered provenance source '+path);
    return {...source,source_path:path,output_path:r.output_path,output_sha256:r.output_sha256,bytes:generated.outputs.get(r.output_path),dependencies:r.source_paths.filter(p=>p!==path),transformations:[r.output_path.endsWith('.dark.svg')?'BE07_explicit_paint_mapping':r.output_path.endsWith('.svg')?'identity':'approved_web_derivation'],permission_ref:path.includes('/back-matter/')?'DEC-WEB-PT2.4-REF-001':'PT2.4-SOURCE-001; PT2.4-IMPL-001; DEC-WEB-PT2.4-REF-001'};
  }));
}
