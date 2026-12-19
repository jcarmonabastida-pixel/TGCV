import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { tmpdir } from 'node:os';
import { applyRevision, CONFIG, digest, identity, materialize, normalize, plan, readRevision, restoreRevision, selectiveReuse, SHELLS } from './maintenance.mjs';

const E='05_ASSETS/TRANSFORMATIONAL_VALUE/';
const D='web/src/content/docs/library/book/';
const A='web/public/assets/book/';
const baseConfig=Buffer.from('ordinary technical config\n');
const config=Buffer.from('preview config\n');
const src=(p,value)=>({path:E+p,sha256:digest(Buffer.from(value))});
const source=(p)=>E+p;
function fixture(version) {
  const b=version==='B';
  const sources=[
    src('a.md','source A'),src('b.md','source B'),src('c.md',b?'updated C':'source C'),
    src(b?'renamed.svg':'old.svg','unchanged illustration'),
    src('stable.md','stable source'),...(b?[src('added.md','new content')]:[src('removed.md','old content')])
  ];
  const links=[{dependent:source('a.md'),dependency:source('b.md')},{dependent:source('b.md'),dependency:source('c.md')}];
  const bytes=new Map(),outputs=[];
  function put(path,value,deps=[]) {
    const bytesValue=Buffer.isBuffer(value)?value:Buffer.from(value);
    bytes.set(path,bytesValue);outputs.push({path,sha256:digest(bytesValue),sources:deps.map(source)});
  }
  put(CONFIG,config);for(const path of SHELLS)put(path,'shell: '+path);
  put(D+'a.md',b?'a resolved to new b':'a resolved to old b',['a.md']);
  put(D+'b.md',b?'b resolved to new c':'b resolved to old c',['b.md']);
  put(D+'c.md',b?'updated C':'source C',['c.md']);
  put(D+'stable.md','stable derivative',['stable.md']);
  put(A+(b?'renamed.svg':'old.svg'),'same SVG',[b?'renamed.svg':'old.svg']);
  put(D+(b?'added.md':'removed.md'),b?'new content':'old content',[b?'added.md':'removed.md']);
  put(D+'contents.md',b?'A B C added':'A B C removed',['a.md','b.md','c.md',b?'added.md':'removed.md']);
  return {manifest:{schema:1,scope:'PREVIEW_ONLY',editorial_commit:(b?'b':'a').repeat(40),
    technical_commit:'c'.repeat(40),authorization_ref:'authorized fixture only',base_config_sha256:digest(baseConfig),
    coverage:'resolved-reference-graph',sources,links,outputs},bytes};
}
function root(t) {const r=mkdtempSync(join(tmpdir(),'book-maintenance-test-'));t.after(()=>rmSync(r,{recursive:true,force:true}));return r;}
function equalSnapshots(a,b) {assert.equal(a.id,b.id);assert.deepEqual(a.manifest,b.manifest);assert.deepEqual(a.bytes,b.bytes);}
function commit(state,v) {return applyRevision(state,v.manifest,v.bytes);}
function archive(parent,name='archive') {
  const r=join(parent,name);mkdirSync(join(r,'web'),{recursive:true});writeFileSync(join(r,CONFIG),baseConfig);
  writeFileSync(join(r,'web','unmanaged.txt'),'preserve');return r;
}

test('complete A, incremental B, full B oracle, idempotent B, restore A and B',t=>{
  const r=root(t), state=join(r,'state'), full=join(r,'full');
  const a=fixture('A'),b=fixture('B');
  const first=commit(state,a);assert.equal(first.plan.mode,'full');
  assert.equal(first.objectsWritten,new Set(a.manifest.outputs.map(o=>o.sha256)).size);
  writeFileSync(join(state,'unmanaged.txt'),'keep');
  const update=commit(state,b);
  assert.equal(update.plan.mode,'incremental');
  assert.deepEqual(update.plan.renames,[{from:source('old.svg'),to:source('renamed.svg')}]);
  assert.ok(update.plan.closure.includes(source('a.md'))); // c -> b -> a
  assert.ok(update.plan.affectedOutputs.includes(D+'contents.md'));
  assert.ok(update.plan.removes.includes(D+'removed.md'));
  assert.ok(update.plan.adds.includes(D+'added.md'));
  assert.ok(update.plan.removes.includes(A+'old.svg'));
  assert.ok(update.plan.adds.includes(A+'renamed.svg'));
  assert.ok(update.objectsWritten>0&&update.objectsWritten<b.manifest.outputs.length);
  const oracle=commit(full,b);assert.equal(oracle.plan.mode,'full');
  equalSnapshots(readRevision(state),readRevision(full));
  assert.equal(readRevision(state).bytes.has(D+'removed.md'),false);
  assert.equal(readRevision(state).bytes.has(A+'old.svg'),false);
  const before=readFileSync(join(state,'CURRENT')), objectNames=readdirSync(join(state,'objects')), revs=readdirSync(join(state,'revisions'));
  const twice=commit(state,b);
  assert.equal(twice.plan.mode,'no-op');assert.equal(twice.objectsWritten,0);
  assert.deepEqual(readFileSync(join(state,'CURRENT')),before);
  assert.deepEqual(readdirSync(join(state,'objects')),objectNames);
  assert.deepEqual(readdirSync(join(state,'revisions')),revs);
  restoreRevision(state,first.id);
  assert.equal(readRevision(state).id,identity(a.manifest));
  assert.deepEqual(readRevision(state).bytes,new Map(normalize(a.manifest).outputs.map(o=>[o.path,a.bytes.get(o.path)])));
  assert.equal(readFileSync(join(state,'unmanaged.txt'),'utf8'),'keep');
  restoreRevision(state,update.id);equalSnapshots(readRevision(state),readRevision(full));
});
test('fallback when dependency coverage is incomplete, unexpected output changes or technical base changes',()=>{
  const a=fixture('A'),b=fixture('B');
  assert.equal(plan(a.manifest,{...b.manifest,coverage:'conservative'}).fallback,'dependency-coverage-not-proven');
  assert.equal(plan(a.manifest,{...b.manifest,technical_commit:'d'.repeat(40)}).fallback,'technical-or-authorization-change');
  const o=b.manifest.outputs.find(o=>o.path===D+'stable.md');o.sha256=digest(Buffer.from('unexplained output'));
  assert.equal(plan(a.manifest,b.manifest).fallback,'output-change-outside-dependency-closure');
});
test('link deletion propagates via old and new graph; no false exact rename on ambiguous digest',()=>{
  const a=fixture('A'),b=fixture('B');
  b.manifest.links=b.manifest.links.filter(l=>l.dependent!==source('a.md'));
  assert.ok(plan(a.manifest,b.manifest).closure.includes(source('a.md')));
  b.manifest.sources.push(src('also.svg','unchanged illustration'));
  assert.deepEqual(plan(a.manifest,b.manifest).renames,[]);
});
test('STOP before changing current state, no unadmitted link, bad bytes, traversal, missing shell or revision',t=>{
  const r=root(t), state=join(r,'state'),a=fixture('A'),b=fixture('B');
  const first=commit(state,a);
  const bad={...b.manifest,links:[...b.manifest.links,{dependent:source('a.md'),dependency:source('not-admitted.md')}]};
  assert.throws(()=>applyRevision(state,bad,b.bytes),/Unknown reference dependency/);
  const altered=new Map(b.bytes);altered.set(D+'a.md',Buffer.from('wrong'));
  assert.throws(()=>applyRevision(state,b.manifest,altered),/integrity mismatch/);
  assert.throws(()=>normalize({...b.manifest,outputs:[...b.manifest.outputs,{path:'web/src/content/docs/library/book/../escape.md',sha256:'f'.repeat(64),sources:[source('a.md')]}]}),/Invalid managed output/);
  assert.throws(()=>normalize({...b.manifest,outputs:b.manifest.outputs.filter(o=>o.path!==CONFIG)}),/Missing shell\/config/);
  assert.throws(()=>restoreRevision(state,'f'.repeat(64)));
  assert.equal(readRevision(state).id,first.id);
  assert.equal(readFileSync(join(state,'CURRENT'),'utf8'),first.id+'\n');
  writeFileSync(join(state,'objects',a.manifest.outputs[0].sha256),'corrupt');
  assert.throws(()=>commit(state,b),/Corrupt stored object/);
  assert.equal(readFileSync(join(state,'CURRENT'),'utf8'),first.id+'\n');
});
test('archive materialization includes shell and config without git, keeps unrelated files, preflight collisions and symlinks',t=>{
  const r=root(t), state=join(r,'state'), a=fixture('A');
  commit(state,a);const snap=readRevision(state);
  const target=archive(r);const value=materialize(target,snap);
  assert.equal(value.outputs,a.bytes.size);
  assert.equal(readFileSync(join(target,'web','unmanaged.txt'),'utf8'),'preserve');
  for(const [path,bytes] of snap.bytes)assert.deepEqual(readFileSync(join(target,path)),bytes);
  const collide=archive(r,'collide'), existing=join(collide,D+'a.md');
  mkdirSync(dirname(existing),{recursive:true});writeFileSync(existing,'foreign');
  assert.throws(()=>materialize(collide,snap),/Unmanaged destination collision/);
  assert.equal(readFileSync(existing,'utf8'),'foreign');
  assert.deepEqual(readFileSync(join(collide,CONFIG)),baseConfig);
  const wrong=archive(r,'wrong');writeFileSync(join(wrong,CONFIG),'changed');
  assert.throws(()=>materialize(wrong,snap),/Unexpected technical base/);
  const escape=archive(r,'escape');mkdirSync(join(escape,'web/src/content/docs/library'),{recursive:true});
  symlinkSync(target,join(escape,'web/src/content/docs/library/book'));
  assert.throws(()=>materialize(escape,snap),/Unsafe directory/);
  const checkout=archive(r,'checkout');mkdirSync(join(checkout,'.git'));
  assert.throws(()=>materialize(checkout,snap),/Not an autonomous/);
});
test('reserved state cannot point to an existing unrelated directory or symlinked root',t=>{
  const r=root(t),a=fixture('A');const other=join(r,'other');mkdirSync(other);writeFileSync(join(other,'keep'),'unchanged');
  assert.throws(()=>commit(other,a));assert.equal(readFileSync(join(other,'keep'),'utf8'),'unchanged');
  const state=join(r,'state');commit(state,a);symlinkSync(state,join(r,'symlink'));
  assert.throws(()=>commit(join(r,'symlink'),a),/Unsafe directory/);
});

test('selective rendering reuses unaffected bytes; changed dependency, rename and deletion regenerate safely',t=>{
  const r=root(t),state=join(r,'state'),a=fixture('A'),b=fixture('B');
  commit(state,a);
  const prior=readRevision(state);
  const next={...b.manifest};delete next.outputs;
  const selection=selectiveReuse(prior,next);
  assert.equal(selection.mode,'selective');
  assert.ok(selection.closure.includes(source('a.md')));
  assert.equal(selection.reuseOutput(D+'a.md',[source('a.md')]),null);
  assert.equal(selection.reuseOutput(D+'contents.md',[source('a.md'),source('b.md'),source('c.md'),source('added.md')]),null);
  assert.equal(selection.reuseOutput(A+'renamed.svg',[source('renamed.svg')]),null);
  assert.deepEqual(selection.reuseOutput(D+'stable.md',[source('stable.md')]),b.bytes.get(D+'stable.md'));
  const selective=new Map();
  for(const o of b.manifest.outputs) selective.set(o.path,selection.reuseOutput(o.path,o.sources)??b.bytes.get(o.path));
  assert.deepEqual(selective,b.bytes);
  assert.equal(selective.has(D+'removed.md'),false);
  assert.equal(selectiveReuse(prior,{...next,coverage:'conservative'}).reuseOutput(D+'stable.md',[source('stable.md')]),null);
});
