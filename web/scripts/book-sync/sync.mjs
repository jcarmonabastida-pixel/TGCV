import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { verifyAdmission } from './admission.mjs';
import { editorialTitle, parseEditorial } from './parser.mjs';
import { inventoryDocument } from './inventory.mjs';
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
const catalog = new Map(assets.map(a => [a.source_path, {route: '/' + a.output_path.replace('web/public/', ''), anchors: []}]));
for (const doc of docs) {
  const id = doc.metadata.content_id;
  const prefix = doc.metadata.language === 'en' ? '/en' : '';
  const chapter = /^TV-CH-(\d+)$/.exec(id);
  if (chapter) catalog.set(doc.path, {route: prefix + '/library/book/part-01/ch-' + chapter[1] + '/', anchors: doc.anchors});
}
const references = docs.flatMap(doc => doc.references.map(ref => ({source:doc.path, ...resolveReference(doc.path, ref.target, catalog)})));
const previews = docs.map(doc => transformDocument(doc, {title:editorialTitle({...doc, tree: parseEditorial(doc.bodyWithMetadata ?? blobs.get(doc.path).toString('utf8')).tree})}));
const outputs = new Map(assets.map(a => [a.output_path, a.bytes]));
const manifest = makeManifest({editorialCommit:spec.editorial_commit,technicalCommit:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),rulesVersion:'0.1-diagnostic',scope:'SVG originals only; no promotion',authorizationRef:spec.authorization,entries:assets.map(a=>({...a,permission_ref:spec.authorization}))});
const result = validateCandidate(manifest.entries, outputs, references.filter(r=>!['resolved','external'].includes(r.status)).map(r=>r.source+': '+r.target));
console.log(JSON.stringify({status:'STOP',reason:'Diagnostic only; editorial mappings, bibliography, fidelity and promotion not implemented',admitted:entries.length,documents:docs.length,assets:assets.length,previews:previews.length,referenceCounts:references.reduce((a,r)=>(a[r.status]=(a[r.status]??0)+1,a),{}),validation:result},null,2));
process.exitCode = 1;
