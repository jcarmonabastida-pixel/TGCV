import { execFileSync } from 'node:child_process';
import { lstatSync, mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync } from 'node:fs';
import { dirname, join, resolve, sep } from 'node:path';
import { tmpdir } from 'node:os';
import { applyRevision, CONFIG, digest, materialize, readRevision, restoreRevision, SHELLS } from './maintenance.mjs';
import { shellPages } from './shell.mjs';
import { validateManifestSchema } from './schema-validation.mjs';
import { validateCandidate } from './validator.mjs';

const git=(cwd,...args)=>execFileSync('git',args,{cwd,encoding:'utf8'}).trim();
const repo=realpathSync(git(process.cwd(),'rev-parse','--show-toplevel'));
const head=git(repo,'rev-parse','HEAD');
const inside=(parent,child)=>child===parent||child.startsWith(parent+sep);
function outside(path) {
  const full=resolve(path);
  const parent=realpathSync(dirname(full));
  if (parent!==dirname(full)||inside(repo,full)||inside(full,repo)) throw new Error('Use an isolated directory outside the source checkout');
  return full;
}
function readSafe(root,path) {
  if (!path||/[\\\x00-\x1f]/.test(path)||path.split('/').some(s=>!s||s==='.'||s==='..')) throw new Error('Unsafe path '+path);
  let p=root;
  for (const part of path.split('/')) {
    p=join(p,part);
    const st=lstatSync(p);if (st.isSymbolicLink()) throw new Error('Unexpected symlink '+p);
  }
  if (!lstatSync(p).isFile()) throw new Error('Not a regular file '+p);
  return readFileSync(p);
}
function payload(syncPath,previewPath) {
  const sync=JSON.parse(readFileSync(syncPath,'utf8')), preview=JSON.parse(readFileSync(previewPath,'utf8'));
  if (sync.status!=='STOP'||sync.determinism!=='PASS'||sync.validation?.status!=='PASS'||sync.validation.errors?.length||!sync.staging||
      preview.status!=='PREVIEW_ONLY'||preview.head!==head||preview.source!==head||!preview.root) throw new Error('Rejected diagnostic/preview');
  const stage=realpathSync(sync.staging), work=realpathSync(preview.root);
  if (inside(repo,stage)||inside(repo,work)||git(work,'rev-parse','HEAD')!==head||
      realpathSync(git(work,'rev-parse','--show-toplevel'))!==work||
      realpathSync(git(work,'rev-parse','--path-format=absolute','--git-common-dir'))!==realpathSync(git(repo,'rev-parse','--path-format=absolute','--git-common-dir'))) throw new Error('Unexpected preview worktree');
  if (git(work,'diff','--name-only')!==CONFIG || git(work,'diff','--cached','--name-only')!=='') throw new Error('Unexpected tracked changes in preview');
  const manifest=JSON.parse(readSafe(stage,'manifest.json'));
  validateManifestSchema(manifest);
  if (manifest.technical_commit!==head) throw new Error('Stage revision mismatch');
  const sourceHashes=new Map(), byOutput=new Map(), bytes=new Map();
  for (const e of manifest.entries) {
    if (!/^web\/(?:src\/content\/docs\/(?:en\/)?library\/book\/|public\/assets\/book\/)/.test(e.output_path)) throw new Error('Unexpected derivative path');
    if (sourceHashes.has(e.source_path)&&sourceHashes.get(e.source_path)!==e.source_sha256) throw new Error('Conflicting source SHA');
    sourceHashes.set(e.source_path,e.source_sha256);
    if (!byOutput.has(e.output_path)) byOutput.set(e.output_path,new Set());
    byOutput.get(e.output_path).add(e.source_path);
    for (const dep of e.dependencies??[]) byOutput.get(e.output_path).add(dep);
    if (!bytes.has(e.output_path)) {
      const b=readSafe(stage,e.output_path), w=readSafe(work,e.output_path);
      if (!b.equals(w)) throw new Error('Preview derivative differs from staging: '+e.output_path);
      bytes.set(e.output_path,b);
    }
  }
  const check=validateCandidate(manifest.entries,bytes);
  if (check.status!=='PASS'||bytes.size!==preview.outputs||bytes.size!==sync.generatedOutputs||
      manifest.entries.length!==sync.manifestRelations) throw new Error('Rejected staged derivatives');
  for (const lang of ['es','en']) for (const [route,body] of shellPages(lang)) {
    const path='web/src/content/docs'+route+'index.md', b=readSafe(work,path);
    if (!SHELLS.includes(path)||!b.equals(Buffer.from(body))||bytes.has(path)) throw new Error('Unexpected preview shell '+path);
    bytes.set(path,b);byOutput.set(path,new Set());
  }
  const baseConfig=execFileSync('git',['show',head+':'+CONFIG],{cwd:repo});
  const config=readSafe(work,CONFIG);
  if (baseConfig.equals(config)) throw new Error('Preview configuration not adapted');
  bytes.set(CONFIG,config);byOutput.set(CONFIG,new Set());
  const links=sync.referenceDependencies??[];
  if (!Array.isArray(links)) throw new Error('Invalid diagnostic dependencies');
  const coverage=sync.dependencyCoverage==='resolved-reference-graph'?'resolved-reference-graph':'conservative';
  const n={schema:1,scope:'PREVIEW_ONLY',editorial_commit:manifest.editorial_commit,
    technical_commit:head,authorization_ref:manifest.authorization_ref,base_config_sha256:digest(baseConfig),coverage,
    sources:[...sourceHashes].map(([path,sha256])=>({path,sha256})),links,
    outputs:[...bytes].map(([path,b])=>({path,sha256:digest(b),sources:[...byOutput.get(path)]}))};
  return {manifest:n,bytes};
}
const [mode,stateArg,...args]=process.argv.slice(2);
if (!stateArg) throw new Error('capture STATE SYNC.json PREVIEW.json | restore STATE ID | materialize STATE DEST [ID]');
const state=outside(stateArg);
let result;
if (mode==='capture'&&args.length===2) {
  const {manifest,bytes}=payload(...args);
  result=applyRevision(state,manifest,bytes);
} else if (mode==='restore'&&args.length===1) {
  result=restoreRevision(state,args[0]);
} else if (mode==='materialize'&&(args.length===1||args.length===2)) {
  const root=outside(args[0]);if (inside(root,state)||inside(state,root)) throw new Error('Archive and state must be distinct');
  const snapshot=readRevision(state,args[1]);
  if (snapshot.manifest.technical_commit!==head) throw new Error('Checkout the exact technical base before materializing');
  mkdirSync(root); // Destination must not exist; never overlay a checkout or user folder.
  const tarRoot=mkdtempSync(join(tmpdir(),'tgcv-book-archive-'));
  try {
    const archive=join(tarRoot,'web.tar');
    execFileSync('git',['archive','--format=tar','--output',archive,head,'web'],{cwd:repo});
    execFileSync('tar',['-xf',archive,'-C',root]);
    result=materialize(root,snapshot);
  } catch(e) {rmSync(root,{recursive:true,force:true});throw e;}
  finally {rmSync(tarRoot,{recursive:true,force:true});}
} else throw new Error('Invalid maintenance arguments');
console.log(JSON.stringify(result,null,2));
