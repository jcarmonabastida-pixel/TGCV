import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { verifyAdmission } from './admission.mjs';
import { editorialTitle, parseEditorial } from './parser.mjs';
import { inventoryDocument } from './inventory.mjs';
import { applyApprovedReferences, approvedResearchDisposition } from './approved-references.mjs';
import { buildCatalog } from './catalog.mjs';
import { resolveReference } from './resolver.mjs';
import { originalAsset } from './assets.mjs';
import { transformDocument } from './transformer.mjs';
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
const previews = docs.map(doc => transformDocument(doc, {title:editorialTitle({...doc, tree: parseEditorial(doc.bodyWithMetadata ?? blobs.get(doc.path).toString('utf8')).tree})}));
const outputs = new Map(assets.map(a => [a.output_path, a.bytes]));
const manifest = makeManifest({editorialCommit:spec.editorial_commit,technicalCommit:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),rulesVersion:'0.1-diagnostic',scope:'SVG originals only; no promotion',authorizationRef:spec.authorization,entries:assets.map(a=>({...a,permission_ref:spec.authorization}))});
const result = validateCandidate(manifest.entries, outputs, references.filter(r=>!['resolved','external','narrative_preserved'].includes(r.status)).map(r=>r.source+': '+r.target));
console.log(JSON.stringify({status:'STOP',reason:'Diagnostic only; reference dispositions implemented, rendered bibliography, fidelity and promotion pending',admitted:entries.length,documents:docs.length,assets:assets.length,previews:previews.length,reviewCounts,referenceCounts:references.reduce((a,r)=>(a[r.status]=(a[r.status]??0)+1,a),{}),validation:result},null,2));
process.exitCode = 1;
