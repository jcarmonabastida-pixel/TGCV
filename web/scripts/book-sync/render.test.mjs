import test from 'node:test';
import assert from 'node:assert/strict';
import { inventoryDocument } from './inventory.mjs';
import { renderManuscript, renderBibliography } from './render.mjs';
const source='---\ncontent_id: TV-CH-03\nlanguage: es\ntitle: Prueba\n---\n## 3.1 Ejemplo\n\n[Texto **original**](../internal.md) y [otro](other.md).\n';
test('preserves narrative emphasis and rewrites approved destination',()=>{
 const doc=inventoryDocument('fixture.md',source);
 const result=renderManuscript(doc,source,[{target:'../internal.md',status:'narrative_preserved'},{target:'other.md',status:'resolved',href:'/library/book/other/'}]);
 assert.ok(result.includes('Texto **original** y [otro](/library/book/other/)'));
 assert.ok(result.includes('id="section-3-1"'));
 assert.ok(!result.includes('internal.md'));
});
test('stops on unresolved or mismatched reference',()=>{
 const doc=inventoryDocument('fixture.md',source);
 assert.throws(()=>renderManuscript(doc,source,[]));
 assert.throws(()=>renderManuscript(doc,source,[{target:'../internal.md',status:'pending_review'},{target:'other.md',status:'external'}]));
});
test('bibliography preserves original citations and stable anchors',()=>{
 const result=renderBibliography({lang:'es',appendix:{body:'# Referencias\n\nOriginal.'},chapter:{entries:[{registry_ids:['TV-REF-031'],citation:'- Cita original.'}]}});
 assert.ok(result.includes('Original.'));
 assert.ok(result.includes('id="tv-ref-031" data-book-entry="references"'));
 assert.ok(result.includes('- Cita original.'));
});

test('bibliography leaves the internal registry as text and marks only real entries',()=>{
 for(const lang of ['es','en']){
  const result=renderBibliography({lang,appendix:{body:'# Title\n\n<a id="tv-ref-007"></a>\n- [External](https://example.org/source)\n\nRegistry: [references/references.yml](../../../references/references.yml).'},chapter:{entries:[{registry_ids:['TV-REF-031'],citation:'- Citation.'}]}});
  assert.ok(result.includes('Registry: references/references.yml.'));
  assert.ok(!result.includes('../../../references/references.yml'));
  assert.ok(result.includes('[External](https://example.org/source)'));
  assert.equal((result.match(/data-book-entry="references"/g)||[]).length,2);
  assert.ok(result.includes('id="tv-ref-007" data-book-entry="references"'));
 }
});
