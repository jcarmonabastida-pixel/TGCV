import test from 'node:test';
import assert from 'node:assert/strict';
import { assertDeterministic } from './staging.mjs';
import { makeManifest } from './manifest.mjs';
import { validateCandidate } from './validator.mjs';
import { validateManifestSchema } from './schema-validation.mjs';
import { sha256 } from './assets.mjs';
test('repeat generation must preserve bytes and inventory',()=>{
 const a={outputs:new Map([['x',Buffer.from('a')]]),relations:[{output_path:'x'}]};
 assert.doesNotThrow(()=>assertDeterministic(a,a));
 assert.throws(()=>assertDeterministic(a,{...a,outputs:new Map([['x',Buffer.from('b')]])}));
});
test('multiple sources may share one derivative; duplicate relations rejected',()=>{
 const bytes=Buffer.from('example'),output_path='web/src/content/docs/library/book/glossary.md';
 const entry={content_id:'TV-TERM-001',language:'es',source_path:'a.md',source_sha256:sha256(bytes),output_path,output_sha256:sha256(bytes),permission_ref:'test',bytes};
 const args={editorialCommit:'a'.repeat(40),technicalCommit:'b'.repeat(40),rulesVersion:'test',scope:'test',authorizationRef:'test'};
 const m=makeManifest({...args,entries:[entry,{...entry,source_path:'b.md'}]});
 assert.equal(validateManifestSchema(m),true);
 assert.equal(validateCandidate(m.entries,new Map([[output_path,bytes]])).status,'PASS');
 assert.throws(()=>makeManifest({...args,entries:[entry,entry]}));
 assert.throws(()=>validateManifestSchema({...m,unexpected:true}));
});
