import { test } from 'node:test';
import assert from 'node:assert/strict';
import { sectionAliases, buildCatalog } from './catalog.mjs';
import { resolveReference } from './resolver.mjs';
test('original accented section anchors map exactly', () => {
 const source = '05_ASSETS/TRANSFORMATIONAL_VALUE/book/es/ch.md';
 const sections = [{title:'6.4 Posibilidad no es acción; acción no es resultado',anchor:'section-6-4'}];
 const catalog = new Map([[source,{route:'/library/book/part-01/ch-06/',anchors:['section-6-4'],anchorMap:sectionAliases(sections)}]]);
 assert.equal(resolveReference(source,'#64-posibilidad-no-es-acción-acción-no-es-resultado',catalog).href,'/library/book/part-01/ch-06/#section-6-4');
 assert.equal(resolveReference(source,'#64-incorrecto',catalog).status,'pending_review');
});
test('glossary pair shares canonical anchor', () => {
 const docs = ['es','en'].map(language=>({path:'05_ASSETS/TRANSFORMATIONAL_VALUE/glossary/'+language+'/'+(language==='es'?'accion':'action')+'.md',metadata:{content_id:'TV-TERM-001',language,status:'approved'}}));
 const catalog = buildCatalog(docs,[]);
 assert.equal(catalog.get(docs[0].path).defaultAnchor,'action');
 assert.equal(catalog.get(docs[1].path).defaultAnchor,'action');
});
