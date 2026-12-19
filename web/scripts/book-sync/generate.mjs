import { renderManuscript, renderBibliography } from './render.mjs';
import { renderGlossary, renderContents } from './collections.mjs';
import { darkAsset } from './dark-assets.mjs';
import { sha256 } from './assets.mjs';

export function generateBook({docs,assets,catalog,blobs,references,bibliography,reuseOutput=()=>null}) {
  const outputs=new Map(), relations=[], reused=[], regenerated=[];
  const originals=new Map(docs.map(d=>[d.path,blobs.get(d.path).toString('utf8')]));
  const dispositions=new Map(docs.map(d=>[d.path,[]]));
  for(const r of references) {
    if(!dispositions.has(r.source)) throw new Error('Unknown reference source');
    dispositions.get(r.source).push(r);
  }
  function put(path,produce,sources) {
    if(outputs.has(path)||!path.startsWith('web/')||path.split('/').includes('..')) throw new Error('Invalid output '+path);
    const sourcePaths=[...new Set(sources)].sort();
    const previous=reuseOutput(path,sourcePaths);
    const value=previous??produce();
    const bytes=Buffer.isBuffer(value)?value:Buffer.from(value,'utf8');
    (previous===null||previous===undefined?regenerated:reused).push(path);
    outputs.set(path,bytes);
    relations.push({output_path:path,output_sha256:sha256(bytes),source_paths:sourcePaths});
  }
  const docPath=route=>'web/src/content/docs'+route.slice(0,-1)+'.md';
  for(const a of assets) {
    put(a.output_path,()=>a.bytes,[a.source_path]);
    put(a.output_path.replace(/\.svg$/,'.dark.svg'),()=>darkAsset(a.bytes),[a.source_path]);
  }
  for(const d of docs.filter(d=>!d.metadata.content_id.startsWith('TV-TERM-'))) {
    put(docPath(catalog.get(d.path).route),()=>renderManuscript(d,originals.get(d.path),dispositions.get(d.path)),[d.path]);
  }
  for(const lang of ['es','en']) {
    const prefix=(lang==='en'?'/en':'')+'/library/book/';
    const local=docs.filter(d=>d.metadata.language===lang);
    const bib=bibliography.sources.find(s=>s.lang===lang);
    if(!bib) throw new Error('Missing bibliography language');
    put(docPath(prefix+'glossary/'),()=>renderGlossary(lang,docs,catalog,originals,dispositions),local.filter(d=>d.metadata.content_id.startsWith('TV-TERM-')).map(d=>d.path));
    put(docPath(prefix+'contents/'),()=>renderContents(lang,docs,catalog,originals),local.filter(d=>d.metadata.content_id.startsWith('TV-CH-')).map(d=>d.path));
    put(docPath(prefix+'references/'),()=>renderBibliography(bib),[bib.appendix.path,bib.chapter.path]);
  }
  return {outputs,relations:relations.sort((a,b)=>a.output_path.localeCompare(b.output_path,'en')),reused:reused.sort(),regenerated:regenerated.sort()};
}
