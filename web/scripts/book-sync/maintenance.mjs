import { createHash } from 'node:crypto';
import { closeSync, linkSync, lstatSync, mkdirSync, mkdtempSync, openSync, readFileSync, readdirSync, realpathSync, renameSync, rmSync, unlinkSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';

const MARKER = 'TGCV book preview maintenance v1\n';
const HEX = /^[a-f0-9]{64}$/;
const COMMIT = /^[a-f0-9]{40}$/;
const SOURCE = '05_ASSETS/TRANSFORMATIONAL_VALUE/';
export const CONFIG = 'web/astro.config.mjs';
export const SHELLS = ['web/src/content/docs/library/book/index.md', 'web/src/content/docs/library/book/part-01/index.md', 'web/src/content/docs/en/library/book/index.md', 'web/src/content/docs/en/library/book/part-01/index.md'].sort();
const TECHNICAL = new Set([CONFIG, ...SHELLS]);
export const digest = bytes => createHash('sha256').update(bytes).digest('hex');
const json = value => Buffer.from(JSON.stringify(value, null, 2) + '\n');
const sorted = items => [...items].sort();
function fail(message) { throw new Error(message); }
function safePath(p) {
  return typeof p === 'string' && !/[\\\x00-\x1f]/.test(p) && p.split('/').every(s => s && s !== '.' && s !== '..');
}
function sourcePath(p) { return safePath(p) && p.startsWith(SOURCE); }
function outputPath(p) {
  return safePath(p) && (p === CONFIG ||
    /^web\/src\/content\/docs\/(?:en\/)?library\/book\/.+\.md$/.test(p) ||
    /^web\/public\/assets\/book\/.+\.svg$/.test(p));
}
function regular(path) {
  const stat = lstatSync(path);
  if (!stat.isFile() || stat.isSymbolicLink()) fail('Not a regular file: ' + path);
  return readFileSync(path);
}
function directory(path) {
  if (!lstatSync(path).isDirectory() || realpathSync(path) !== resolve(path)) fail('Unsafe directory: ' + path);
}
function present(path) { try { lstatSync(path); return true; } catch (e) { if (e.code === 'ENOENT') return false; throw e; } }
function uniqueSorted(values, label, predicate) {
  if (!Array.isArray(values) || !values.every(predicate) || new Set(values).size !== values.length) fail('Invalid ' + label);
  return sorted(values);
}
function requireKeys(obj, keys) {
  if (!obj || typeof obj !== 'object' || Array.isArray(obj) || Object.keys(obj).sort().join('|') !== keys.sort().join('|')) fail('Unexpected manifest fields');
}
export function normalize(input) {
  requireKeys(input, ['schema','scope','editorial_commit','technical_commit','authorization_ref','base_config_sha256','coverage','sources','links','outputs']);
  if (input.schema !== 1 || input.scope !== 'PREVIEW_ONLY' || !COMMIT.test(input.editorial_commit) ||
      !COMMIT.test(input.technical_commit) || !HEX.test(input.base_config_sha256) ||
      typeof input.authorization_ref !== 'string' || !input.authorization_ref.trim() ||
      !['resolved-reference-graph','conservative'].includes(input.coverage)) fail('Invalid preview provenance');
  if (![input.sources,input.links,input.outputs].every(Array.isArray) || !input.sources.length || !input.outputs.length) fail('Empty inventory');
  const sourceIds = new Set();
  const sources = input.sources.map(s => {
    requireKeys(s,['path','sha256']);
    if (!sourcePath(s.path) || !HEX.test(s.sha256) || sourceIds.has(s.path)) fail('Invalid source inventory');
    sourceIds.add(s.path);
    return {path:s.path,sha256:s.sha256};
  }).sort((a,b)=>a.path < b.path ? -1 : a.path > b.path ? 1 : 0);
  const links = input.links.map(l => {
    requireKeys(l,['dependent','dependency']);
    if (!sourceIds.has(l.dependent) || !sourceIds.has(l.dependency)) fail('Unknown reference dependency');
    return [l.dependent,l.dependency];
  });
  const linkKeys = links.map(l=>JSON.stringify(l));
  if (new Set(linkKeys).size !== links.length) fail('Duplicate dependencies');
  const paths = new Set();
  const outputs = input.outputs.map(o => {
    requireKeys(o,['path','sha256','sources']);
    if (!outputPath(o.path) || !HEX.test(o.sha256) || paths.has(o.path)) fail('Invalid managed output');
    paths.add(o.path);
    const deps = uniqueSorted(o.sources,'output sources',p=>sourceIds.has(p));
    if (TECHNICAL.has(o.path) ? deps.length !== 0 : deps.length === 0) fail('Missing or unexpected output provenance: '+o.path);
    return {path:o.path,sha256:o.sha256,sources:deps};
  }).sort((a,b)=>a.path < b.path ? -1 : a.path > b.path ? 1 : 0);
  if ([...TECHNICAL].some(p=>!paths.has(p))) fail('Missing shell/config inventory');
  for (const p of paths) {
    const parts=p.split('/');
    for (let i=1;i<parts.length;i++) if (paths.has(parts.slice(0,i).join('/'))) fail('File/directory collision');
  }
  return {schema:1,scope:'PREVIEW_ONLY',editorial_commit:input.editorial_commit,technical_commit:input.technical_commit,
    authorization_ref:input.authorization_ref,base_config_sha256:input.base_config_sha256,coverage:input.coverage,
    sources,links:sorted(linkKeys).map(k=>{const [dependent,dependency]=JSON.parse(k);return {dependent,dependency};}),outputs};
}
export function identity(input) { return digest(json(normalize(input))); }
export function plan(previous, next) {
  const n=normalize(next), p=previous && normalize(previous);
  const oldOutputs=new Map((p?.outputs ?? []).map(o=>[o.path,o]));
  const newOutputs=new Map(n.outputs.map(o=>[o.path,o]));
  const adds=sorted([...newOutputs.keys()].filter(k=>!oldOutputs.has(k)));
  const removes=sorted([...oldOutputs.keys()].filter(k=>!newOutputs.has(k)));
  const modifies=sorted([...newOutputs.keys()].filter(k=>oldOutputs.has(k)&&oldOutputs.get(k).sha256!==newOutputs.get(k).sha256));
  const oldSources=new Map((p?.sources ?? []).map(s=>[s.path,s.sha256]));
  const newSources=new Map(n.sources.map(s=>[s.path,s.sha256]));
  const sourceAdds=sorted([...newSources.keys()].filter(k=>!oldSources.has(k)));
  const sourceRemoves=sorted([...oldSources.keys()].filter(k=>!newSources.has(k)));
  const sourceModifies=sorted([...newSources.keys()].filter(k=>oldSources.has(k)&&oldSources.get(k)!==newSources.get(k)));
  const renames=[];
  for (const from of sourceRemoves) {
    const to=sourceAdds.filter(k=>newSources.get(k)===oldSources.get(from));
    if (to.length===1 && sourceRemoves.filter(k=>oldSources.get(k)===newSources.get(to[0])).length===1) renames.push({from,to:to[0]});
  }
  const dirty=new Set([...sourceAdds,...sourceRemoves,...sourceModifies]);
  const oldLinks=new Set((p?.links??[]).map(l=>JSON.stringify(l)));
  const newLinks=new Set(n.links.map(l=>JSON.stringify(l)));
  for (const k of [...oldLinks,...newLinks]) if (oldLinks.has(k)!==newLinks.has(k)) dirty.add(JSON.parse(k).dependent);
  const rev=new Map();
  for (const {dependent,dependency} of [...(p?.links??[]),...n.links]) {
    if (!rev.has(dependency)) rev.set(dependency,new Set());
    rev.get(dependency).add(dependent);
  }
  const queue=[...dirty];
  for (let i=0;i<queue.length;i++) for (const d of rev.get(queue[i])??[]) if (!dirty.has(d)) {dirty.add(d);queue.push(d);}
  const affected=new Set([...oldOutputs.values(),...newOutputs.values()].filter(o=>o.sources.some(s=>dirty.has(s))).map(o=>o.path));
  let fallback=null;
  if (!p) fallback='initial-full';
  else if (p.technical_commit!==n.technical_commit || p.base_config_sha256!==n.base_config_sha256 || p.authorization_ref!==n.authorization_ref) fallback='technical-or-authorization-change';
  else if (p.coverage!=='resolved-reference-graph'||n.coverage!=='resolved-reference-graph') fallback='dependency-coverage-not-proven';
  else if ([...adds,...removes,...modifies].some(k=>!affected.has(k))) fallback='output-change-outside-dependency-closure';
  const noOp=!!p&&identity(p)===identity(n);
  return {mode:noOp?'no-op':fallback?'full':'incremental',fallback:noOp?null:fallback,sourceAdds,sourceRemoves,sourceModifies,renames,
    closure:sorted(dirty),affectedOutputs:sorted(affected),adds,removes,modifies,unchanged:n.outputs.length-adds.length-modifies.length,
    index:'rebuild-on-materialization'};
}
function validateBytes(manifest, bytes) {
  if (!(bytes instanceof Map) || bytes.size!==manifest.outputs.length) fail('Managed byte inventory mismatch');
  for (const o of manifest.outputs) {
    const b=bytes.get(o.path);
    if (!Buffer.isBuffer(b)||digest(b)!==o.sha256) fail('Output integrity mismatch: '+o.path);
  }
}
function init(root, create=false) {
  const r=resolve(root);
  if (!present(r)) {
    if (!create) fail('No maintenance state');
    directory(dirname(r)); mkdirSync(r);
    writeFileSync(join(r,'FORMAT'),MARKER,{flag:'wx'});
    mkdirSync(join(r,'objects')); mkdirSync(join(r,'revisions'));
  }
  directory(r);
  if (regular(join(r,'FORMAT')).toString()!==MARKER) fail('Not a dedicated book maintenance state');
  directory(join(r,'objects')); directory(join(r,'revisions'));
  return r;
}
function stateLock(root, fn, create=false) {
  const r=init(root,create), path=join(r,'LOCK');
  const fd=openSync(path,'wx');
  try {return fn(r);} finally {closeSync(fd);unlinkSync(path);}
}
function atomic(root, path, bytes, replace=false) {
  const work=mkdtempSync(join(root,'.write-'));
  try {
    const file=join(work,'data');writeFileSync(file,bytes,{flag:'wx'});
    if (replace) { if (present(path)) regular(path); renameSync(file,path); }
    else linkSync(file,path);
  } finally {rmSync(work,{recursive:true,force:true});}
}
function object(root,hash) {
  if (!HEX.test(hash)) fail('Invalid object identifier');
  const bytes=regular(join(root,'objects',hash));
  if (digest(bytes)!==hash) fail('Corrupt stored object: '+hash);
  return bytes;
}
function revision(root,id) {
  if (!HEX.test(id)) fail('Invalid revision identifier');
  const bytes=regular(join(root,'revisions',id+'.json'));
  const manifest=normalize(JSON.parse(bytes.toString()));
  if (digest(bytes)!==id || !bytes.equals(json(manifest))) fail('Corrupt revision manifest');
  for (const h of new Set(manifest.outputs.map(o=>o.sha256))) object(root,h);
  return manifest;
}
function current(root) {
  const path=join(root,'CURRENT');
  if (!present(path)) return null;
  const id=regular(path).toString().trim();revision(root,id);
  return id;
}
export function applyRevision(root,input,bytes) {
  const n=normalize(input);validateBytes(n,bytes);
  return stateLock(root,r=>{
    const before=current(r), old=before?revision(r,before):null, delta=plan(old,n);
    const id=identity(n);
    if (before===id) return {status:'PREVIEW_ONLY',previous:before,id,plan:delta,objectsWritten:0};
    let objectsWritten=0;
    for (const o of n.outputs) {
      const path=join(r,'objects',o.sha256);
      if (present(path)) object(r,o.sha256);
      else {atomic(r,path,bytes.get(o.path));objectsWritten++;}
    }
    const rev=join(r,'revisions',id+'.json');
    if (!present(rev)) atomic(r,rev,json(n));
    revision(r,id); // All bytes and canonical manifest verified BEFORE the single pointer swap.
    atomic(r,join(r,'CURRENT'),Buffer.from(id+'\n'),true);
    return {status:'PREVIEW_ONLY',previous:before,id,plan:delta,objectsWritten};
  },true);
}
export function restoreRevision(root,id) {
  return stateLock(root,r=>{
    const before=current(r); if (!before) fail('No current revision');
    revision(r,id);
    if (id!==before) atomic(r,join(r,'CURRENT'),Buffer.from(id+'\n'),true);
    return {status:'PREVIEW_ONLY',previous:before,id,restored:true};
  });
}
export function readRevision(root,id) {
  const r=init(root); const key=id??current(r);if (!key) fail('No current revision');
  const manifest=revision(r,key);
  return {id:key,manifest,bytes:new Map(manifest.outputs.map(o=>[o.path,object(r,o.sha256)]))};
}
function destination(root,p) {
  if (!outputPath(p)) fail('Unsafe output path');
  let cursor=root;
  for (const part of p.split('/').slice(0,-1)) {
    cursor=join(cursor,part);if (present(cursor)) directory(cursor);
  }
  return join(root,p);
}
// Only a disposable, already extracted technical archive. Never a source checkout.
export function materialize(root, snapshot) {
  const target=resolve(root);directory(target);
  if (present(join(target,'.git')) || present(join(target,'05_ASSETS'))) fail('Not an autonomous web-only archive');
  const n=normalize(snapshot.manifest);validateBytes(n,snapshot.bytes);
  if (snapshot.id!==identity(n)) fail('Snapshot identity mismatch');
  // Preflight every destination before modification, including base configuration and symlinks.
  for (const o of n.outputs) {
    const d=destination(target,o.path);
    if (o.path===CONFIG) {
      if (lstatSync(d).nlink!==1 || digest(regular(d))!==n.base_config_sha256) fail('Unexpected technical base configuration');
    } else if (present(d)) fail('Unmanaged destination collision: '+o.path);
  }
  for (const o of n.outputs) {
    const d=destination(target,o.path);
    mkdirSync(dirname(d),{recursive:true});
    writeFileSync(d,snapshot.bytes.get(o.path),{flag:o.path===CONFIG?'w':'wx'});
  }
  for (const o of n.outputs) if (digest(regular(join(target,o.path)))!==o.sha256) fail('Materialized output mismatch');
  return {status:'PREVIEW_ONLY',id:snapshot.id,root:target,outputs:n.outputs.length};
}

// Selective rendering is computed before rendering, from both revisions'
// admitted source identities and incoming references. A full generation is
// the independent oracle; incomplete dependency coverage uses full rendering.
export function selectiveReuse(previous, next) {
  const prior=normalize(previous.manifest);
  validateBytes(prior,previous.bytes);
  const known=new Set(next.sources.map(s=>s.path));
  // Retained old output metadata is a provisional inventory, not a result.
  // Removed sources invalidate their old outputs; new paths are always rendered.
  const provisional=normalize({...prior,...next,outputs:prior.outputs.filter(o=>o.sources.every(s=>known.has(s)))});
  const delta=plan(prior,provisional);
  const dirty=new Set(delta.closure);
  const old=new Map(prior.outputs.map(o=>[o.path,o]));
  const enabled=delta.mode!=='full';
  return {
    mode:enabled?'selective':'full',
    reason:enabled?null:delta.fallback,
    closure:delta.closure,
    reuseOutput(path,sources) {
      if (!enabled) return null;
      const o=old.get(path);
      if (!o||o.sources.some(s=>dirty.has(s))||JSON.stringify(o.sources)!==JSON.stringify(sorted(sources))) return null;
      const bytes=previous.bytes.get(path);
      if (!bytes||digest(bytes)!==o.sha256) fail('Invalid prior derivative');
      return bytes;
    }
  };
}
