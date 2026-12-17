import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { verifyAdmission } from './admission.mjs';
import { inventoryDocument } from './inventory.mjs';
import { applyApprovedReferences, approvedResearchDisposition } from './approved-references.mjs';
import { buildCatalog } from './catalog.mjs';
import { resolveReference } from './resolver.mjs';
import { originalAsset } from './assets.mjs';
import { stageCandidate, assertDeterministic } from './staging.mjs';
import { generateBook } from './generate.mjs';
import { provenanceEntries } from './provenance.mjs';
import { validateManifestSchema } from './schema-validation.mjs';
import { makeManifest } from './manifest.mjs';
import { validateCandidate } from './validator.mjs';

// Read-only diagnostic. No promotion or writes until all editorial mappings are approved.
const spec = JSON.parse(readFileSync(new URL('./admission.json', import.meta.url), 'utf8'));
const blobs = new Map();
const entries = verifyAdmission(spec, (revision, path) => {
  const bytes = execFileSync('git', ['cat-file', 'blob', revision + ':' + path], {maxBuffer: 16 * 1024 * 1024});
  blobs.set(path, bytes);
  return bytes;
});
const docs = entries.filter(e => e.path.endsWith('.md')).map(e => inventoryDocument(e.path, blobs.get(e.path).toString('utf8')));
const assets = entries.filter(e => e.path.endsWith('.svg')).map(e => originalAsset(e, blobs.get(e.path)));
const catalog = buildCatalog(docs, assets);
const load = name => JSON.parse(readFileSync(new URL(name, import.meta.url), 'utf8'));
const mappings = applyApprovedReferences(catalog, load('./DEC-WEB-PT2.4-REF-001.json'), load('./bibliography-candidate.json'), load('./research-mapping-candidate.json'), spec);
const references = docs.flatMap(doc => doc.references.map(ref => ({source:doc.path, ...(approvedResearchDisposition(doc, ref, mappings) ?? resolveReference(doc.path, ref.target, catalog))})));
const bibliography = JSON.parse(readFileSync(new URL('./bibliography-review.json', import.meta.url), 'utf8'));
if (bibliography.editorial_commit !== spec.editorial_commit) throw new Error('Stale bibliography inventory');
const reviewCounts = {};
for (const ref of references.filter(r => r.status === 'pending_review')) {
  const appendix = bibliography.appendices.find(a => a.path === ref.path);
  const fragment = ref.target.split('#')[1];
  const category = appendix ? (appendix.anchors.includes(fragment) && bibliography.registry.ids.includes(fragment.toUpperCase()) ? 'bibliography_known_draft' : 'bibliography_unknown') :
    /\/research-notes\/|\/research-records-ch06\.md$/.test(ref.path ?? '') ? 'research_public_mapping_required' : 'other';
  reviewCounts[category] = (reviewCounts[category] ?? 0) + 1;
}
const generated = generateBook({docs,assets,catalog,blobs,references,bibliography:load('./bibliography-candidate.json')});
assertDeterministic(generated,generateBook({docs,assets,catalog,blobs,references,bibliography:load('./bibliography-candidate.json')}));
const outputs = generated.outputs;
const relations = provenanceEntries(generated,docs,assets,blobs,load('./bibliography-candidate.json'),(path,blob)=>{
  const actual=execFileSync('git',['rev-parse',spec.editorial_commit+':'+path],{encoding:'utf8'}).trim();
  if(actual!==blob) throw new Error('Bibliography source identity mismatch');
  return execFileSync('git',['cat-file','blob',blob]);
});
const manifest = makeManifest({editorialCommit:spec.editorial_commit,technicalCommit:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),rulesVersion:'0.1-diagnostic',scope:'Part I in-memory derivatives; no promotion',authorizationRef:spec.authorization,entries:relations});
validateManifestSchema(manifest);
const result = validateCandidate(manifest.entries, outputs, references.filter(r=>!['resolved','external','narrative_preserved'].includes(r.status)).map(r=>r.source+': '+r.target));
const staging = result.status==='PASS' && process.argv.includes('--stage') ? stageCandidate(outputs,manifest) : null;
console.log(JSON.stringify({staging,determinism:'PASS',status:'STOP',reason:'Diagnostic only; diagnostic or isolated staging only; fidelity, build and promotion pending',admitted:entries.length,documents:docs.length,assets:assets.length,generatedOutputs:generated.outputs.size,manifestRelations:manifest.entries.length,outputInventory:generated.relations,reviewCounts,referenceCounts:references.reduce((a,r)=>(a[r.status]=(a[r.status]??0)+1,a),{}),validation:result},null,2));
process.exitCode = 1;
