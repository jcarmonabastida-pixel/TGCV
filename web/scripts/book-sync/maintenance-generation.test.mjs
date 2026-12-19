import test from 'node:test';
import assert from 'node:assert/strict';
import { originalAsset } from './assets.mjs';
import { buildCatalog } from './catalog.mjs';
import { generateBook } from './generate.mjs';
import { inventoryDocument } from './inventory.mjs';
import { digest, CONFIG, SHELLS, identity, selectiveReuse } from './maintenance.mjs';
import { resolveReference } from './resolver.mjs';
import { assertDeterministic } from './staging.mjs';

const root='05_ASSETS/TRANSFORMATIONAL_VALUE/';
function corpus(version) {
  const b=version==='B', docs=[], assets=[], blobs=new Map(), sources=[];
  const add=(path,bytes)=>{blobs.set(path,bytes);sources.push({path,sha256:digest(bytes)});};
  function manuscript(path,id,lang,title,body) {
    const bytes=Buffer.from('---\ncontent_id: '+id+'\nlanguage: '+lang+'\nstatus: approved\ntitle: '+JSON.stringify(title)+'\n---\n'+body+'\n');
    add(path,bytes);docs.push(inventoryDocument(path,bytes.toString()));
  }
  const bibliography={sources:[]};
  for (const lang of ['es','en']) {
    const part=root+'book/'+lang+'/part-01/';
    for(let i=1;i<=6;i++){
      const n=String(i).padStart(2,'0');
      const body=Array.from({length:i===6?11:9},(_,j)=>'## '+i+'.'+(j+1)+' Section '+i+'-'+(j+1)+'\n\nText.').join('\n\n');
      manuscript(part+'ch-'+n+'.md','TV-CH-'+n,lang,'Chapter '+n,body+(i===1?'\n\n[Reference](ch-02.md)':i===2&&b?'\n\nUpdated section.':''));
    }
    manuscript(part+'synthesis.md','TV-P1-SYN',lang,'Synthesis','Reflection.');
    for(let i=1;i<=43;i++){
      const n=String(i).padStart(3,'0');
      manuscript(root+'glossary/'+lang+'/term-'+n+'.md','TV-TERM-'+n,lang,'Term '+n,i===1&&b&&lang==='es'?'New term wording.':'Definition.');
    }
    const appendix=root+'book/'+lang+'/references.md', body='# Bibliography\n\nApproved fixture.';
    add(appendix,Buffer.from(body));
    bibliography.sources.push({lang,appendix:{path:appendix,body},chapter:{path:part+'ch-06.md',entries:[]}});
    const sameName=b?'renamed':'old';
    for (const [id,name,color] of [['TV-DIA-001',sameName,'white'],[b?'TV-DIA-003':'TV-DIA-002',b?'added':'removed',b?'#176B78':'#9C542F']]) {
      const path=root+'assets/diagrams/'+id+'/source/'+name+'.'+lang+'.svg';
      const svg=Buffer.from('<svg xmlns="http://www.w3.org/2000/svg"><rect fill="'+color+'"/></svg>');
      add(path,svg);assets.push(originalAsset({path,sha256:digest(svg)},svg));
    }
  }
  const catalog=buildCatalog(docs,assets);
  const references=docs.flatMap(d=>d.references.map(r=>({source:d.path,...resolveReference(d.path,r.target,catalog)})));
  const links=references.map(r=>({dependent:r.source,dependency:r.path}));
  const meta={schema:1,scope:'PREVIEW_ONLY',editorial_commit:(b?'b':'a').repeat(40),
    technical_commit:'c'.repeat(40),authorization_ref:'authorized synthetic fixture only',base_config_sha256:digest(Buffer.from('ordinary config')),
    coverage:'resolved-reference-graph',sources,links};
  return {input:{docs,assets,catalog,blobs,references,bibliography},meta};
}
function snapshot(gen,meta) {
  const bytes=new Map(gen.outputs), outputs=gen.relations.map(r=>({path:r.output_path,sha256:r.output_sha256,sources:r.source_paths}));
  for(const path of [CONFIG,...SHELLS]){
    const b=Buffer.from('fixture: '+path);bytes.set(path,b);outputs.push({path,sha256:digest(b),sources:[]});
  }
  const manifest={...meta,outputs};
  return {id:identity(manifest),manifest,bytes};
}
test('real generator selective vs full rendering on modified bilingual synthetic corpus',()=>{
  const a=corpus('A'), b=corpus('B');
  const old=generateBook(a.input), before=snapshot(old,a.meta);
  const selection=selectiveReuse(before,b.meta);
  assert.equal(selection.mode,'selective');
  const partial=generateBook({...b.input,reuseOutput:selection.reuseOutput});
  const full=generateBook(b.input);
  assertDeterministic(partial,full);
  assert.ok(partial.reused.length>0&&partial.regenerated.length>0);
  assert.ok(partial.regenerated.includes('web/src/content/docs/library/book/part-01/ch-01.md'));
  assert.ok(partial.regenerated.includes('web/src/content/docs/library/book/glossary.md'));
  assert.ok(partial.regenerated.includes('web/src/content/docs/library/book/contents.md'));
  assert.ok(partial.reused.includes('web/src/content/docs/en/library/book/glossary.md'));
  assert.ok([...partial.outputs.keys()].some(p=>p.includes('renamed.es.svg')));
  assert.ok(![...partial.outputs.keys()].some(p=>p.includes('removed.')||p.includes('old.')));
  assert.equal(snapshot(partial,b.meta).id,snapshot(full,b.meta).id);
});
