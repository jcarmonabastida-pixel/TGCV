import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {projectPublicCatalog} from '../src/lib/moi/moi-public-projection.mjs';
import {query,readSelection,writeSelection,selectionUrl,validSelection} from '../src/lib/moi/moi-query.mjs';
const json=name=>JSON.parse(readFileSync(new URL('../src/lib/moi/'+name+'.json',import.meta.url),'utf8'));
const technical=json('moi-catalog'),publicData=json('moi-public-catalog'),assets=json('moi-public-assets');
const signature=results=>results.map(x=>({id:x.id,title:x.title,contexts:x.contexts.map(c=>({op:c.op,need:c.need,area:c.area,kind:c.kind,justification:c.justification,characterization:c.characterization&&{potential:c.characterization.potential,maturity:c.characterization.maturity,partial:c.characterization.partial,dimensions:c.characterization.dimensions}}))}));
test('public projection is exact and excludes technical fields',()=>{
 assert.deepEqual(publicData,projectPublicCatalog(technical));
 const serialized=JSON.stringify(publicData);
 for(const key of ['sourceCommit','sources','assetRefs','assetSummary','contextNote','review','relatedPairs','groupedJustificationRequiresReview'])assert.ok(!serialized.includes(JSON.stringify(key)+':'),key);
 for(const marker of ['contextual-editorial-review-pending',technical.sourceCommit])assert.ok(!serialized.includes(marker),marker);
 assert.deepEqual(Object.keys(publicData),['needs','areas','families','opportunities','matches','characterizations']);
 assert.deepEqual(Object.keys(assets).sort(),publicData.opportunities.map(o=>o.id).sort());
 assert.equal(publicData.opportunities.length,16);
 assert.equal(new Set(publicData.opportunities.map(o=>o.id)).size,16);
 assert.equal(publicData.matches.length,88);
 assert.equal(publicData.matches.filter(m=>m.kind==='direct').length,64);
 assert.equal(publicData.matches.filter(m=>m.kind==='complementary').length,24);
 assert.equal(publicData.characterizations.length,16);
});
const cases=[{},...technical.needs.map(n=>({need:n.id})),...technical.areas.map(a=>({area:a.id})),...technical.needs.flatMap(n=>technical.areas.map(a=>({need:n.id,area:a.id})))];
for(const locale of ['es','en']){
 for(const selection of cases){
  test(locale+' '+(writeSelection(selection)||'unfiltered')+' preserves contextual semantics',()=>{
   const options={...selection,locale};
   const actual=query(publicData,options);
   assert.deepEqual(signature(actual),signature(query(technical,options)));
   const expected=technical.matches.filter(m=>(!selection.need||m.need===selection.need)&&(!selection.area||m.area===selection.area));
   assert.equal(actual.flatMap(x=>x.contexts).length,expected.length);
   for(const row of actual)for(const m of row.contexts){
    assert.equal(m.op,row.id);
    assert.ok(expected.some(x=>x.op===m.op&&x.need===m.need&&x.area===m.area));
    const exact=technical.characterizations.find(c=>c.op===m.op&&c.need===m.need&&c.area===m.area);
    assert.equal(Boolean(m.characterization),Boolean(exact));
   }
   if(!selection.need&&!selection.area){
    assert.equal(actual.length,16);
    assert.equal(actual.flatMap(x=>x.contexts).filter(m=>!m.characterization).length,72);
   }
  });
 }
 for(const o of technical.opportunities){
  test(locale+' direct URL '+o.id,()=>{
   const all=query(publicData,{locale,op:o.id});
   assert.deepEqual(all.map(x=>x.id),[o.id]);
   for(const m of technical.matches.filter(m=>m.op===o.id)){
    const selected=query(publicData,{locale,op:o.id,need:m.need,area:m.area});
    assert.equal(selected.length,1);assert.equal(selected[0].contexts.length,1);
   }
   for(const {need,area} of cases.filter(s=>s.need&&s.area)){
    assert.equal(query(publicData,{locale,op:o.id,need,area}).length,Number(technical.matches.some(m=>m.op===o.id&&m.need===need&&m.area===area)));
   }
  });
 }
 test(locale+' invalid filters fail closed',()=>{
  for(const s of [{need:'unknown'},{area:'unknown'},{op:'unknown'},{need:'',area:'A1'},{need:'N1',op:'unknown'}])assert.deepEqual(query(publicData,{locale,...s}),[]);
 });
}
test('selection URL round trip, language route and reset',()=>{
 const state={need:'N5',area:'A1',op:'OP-01'};
 const es=selectionUrl('https://example.test/library/research/opportunities/#_top',state);
 const en=selectionUrl('https://example.test/en/library/research/opportunities/#_top',readSelection(es.searchParams));
 assert.deepEqual(readSelection(en.searchParams),state);
 assert.equal(en.pathname,'/en/library/research/opportunities/');
 assert.equal(en.hash,'#_top');
 assert.equal(selectionUrl(en,{}).search,'');
 assert.equal(selectionUrl('https://example.test/?other=1&need=bad',{area:'A2'}).search,'?other=1&area=A2');
 assert.deepEqual(validSelection(publicData,{need:'N5',area:'bad',op:'bad'}),{need:'N5',area:undefined,op:undefined});
 assert.deepEqual(query(publicData,{locale:'invalid'}),[]);
});
test('MOI browser entry points use only the public catalogue',()=>{
 for(const path of ['components/moi/renderOpportunityCards.ts','components/moi/MoiConnectionMap.astro','components/home/MoiConstellation.astro','lib/moi/moi-navigation.ts','lib/moi/moi-query.mjs']){
  const content=readFileSync(new URL('../src/'+path,import.meta.url),'utf8');
  assert.ok(!content.includes('moi-catalog.json'),path);assert.ok(!content.includes('moi-public-projection'),path);
 }
});

test('approved editorial catalogue is reproduced exactly',()=>{
 const editorial=JSON.parse(readFileSync(new URL('../src/lib/moi/moi-editorial-approved.json',import.meta.url),'utf8'));
 assert.equal(editorial.status,'editorial-approved');
 assert.deepEqual(publicData.matches,editorial.matches);
 assert.deepEqual(publicData.characterizations.map(({op,need,area,potential,maturity,partial})=>({op,need,area,potential,maturity,partial})),editorial.characterizations);
});

test('PT5.1 approved matrix and no inherited characterization',()=>{
 const added=[['OP-12','A1','N2'],['OP-12','A2','N2'],['OP-16','A4','N6'],['OP-14','A5','N6'],['OP-05','A5','N5']];
 const keys=publicData.matches.map(m=>[m.op,m.area,m.need].join('/'));
 assert.equal(new Set(keys).size,88);
 for(const [op,area,need] of added){
  const match=publicData.matches.find(m=>m.op===op&&m.area===area&&m.need===need);
  assert.equal(match.kind,'direct');
  assert.ok(!publicData.characterizations.some(c=>c.op===op&&c.area===area&&c.need===need));
 }
 assert.equal(publicData.matches.find(m=>m.op==='OP-14'&&m.area==='A4'&&m.need==='N6').kind,'complementary');
 for(const {need,area} of cases.filter(s=>s.need&&s.area))for(const lang of ['es','en']){
  const rows=query(publicData,{need,area,locale:lang});assert.ok(rows.length);
  for(const row of rows){assert.equal(row.contexts.length,1);assert.ok(row.contexts[0].justification[lang].trim());}
 }
});
