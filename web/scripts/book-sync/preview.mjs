import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, lstatSync, existsSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { tmpdir } from 'node:os';
import { shellPages } from './shell.mjs';
import { sha256 } from './assets.mjs';
import { validateManifestSchema } from './schema-validation.mjs';
import { validateCandidate } from './validator.mjs';

const stage=resolve(process.argv[2] ?? (()=>{throw new Error('Provide staging directory')})());
const manifest=JSON.parse(readFileSync(join(stage,'manifest.json'),'utf8'));
validateManifestSchema(manifest);
const repo=execFileSync('git',['rev-parse','--show-toplevel'],{encoding:'utf8'}).trim();
const head=execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim();
if(manifest.technical_commit!==head) throw new Error('Regenerate staging at exact preview revision');
const outputs=new Map();
for(const e of manifest.entries) {
 const p=e.output_path;
 if(!/^web\/(src\/content\/docs\/(en\/)?library\/book\/|public\/assets\/book\/)/.test(p)||p.split('/').some(s=>!s||s==='.'||s==='..')||/[\\\x00-\x1f]/.test(p)) throw new Error('Unsafe path '+p);
 if(outputs.has(p)) continue;
 let cursor=stage;
 for(const part of p.split('/')) {cursor=join(cursor,part);if(lstatSync(cursor).isSymbolicLink()) throw new Error('Symlink '+cursor);}
 const bytes=readFileSync(cursor);
 if(sha256(bytes)!==e.output_sha256) throw new Error('Hash mismatch '+p);
 outputs.set(p,bytes);
}
const check=validateCandidate(manifest.entries,outputs);
if(check.status!=='PASS') throw new Error(JSON.stringify(check));
const root=mkdtempSync(join(tmpdir(),'tgcv-book-preview-'));
execFileSync('git',['worktree','add','--detach',root,head],{cwd:repo,stdio:['ignore',2,2]});
try {
 for(const [p,bytes] of outputs) {
  const target=join(root,p);
  let cursor=root;
  for(const part of p.split('/').slice(0,-1)){cursor=join(cursor,part);if(existsSync(cursor)&&lstatSync(cursor).isSymbolicLink())throw new Error('Destination symlink '+cursor);}
  mkdirSync(dirname(target),{recursive:true});
  writeFileSync(target,bytes,{flag:'wx'});
 }
 for(const lang of ['es','en']) for(const [route,body] of shellPages(lang)){
  const target=join(root,'web/src/content/docs',route.slice(1),'index.md');
  mkdirSync(dirname(target),{recursive:true});
  writeFileSync(target,body,{flag:'wx'});
 }
 const config=join(root,'web/astro.config.mjs');
 const original=readFileSync(config,'utf8');
 const old="{ label: 'Libro', translations: { en: 'Book' }, items: [{ slug: 'library/preview/book' }] }";
 const replacement="{ label: 'Valor Transformacional', translations: { en: 'Transformational Value' }, items: [{ slug: 'library/book', label: 'Introducción', translations: { en: 'Introduction' } }, { slug: 'library/book/contents' }, { label: 'Parte I · Comprendiendo las transformaciones', translations: { en: 'Part I · Understanding Transformation' }, items: [{ slug: 'library/book/part-01' }, "+Array.from({length:6},(_,i)=>"{ slug: 'library/book/part-01/ch-0"+(i+1)+"' }").join(', ')+", { slug: 'library/book/part-01/synthesis' }] }, { slug: 'library/book/glossary' }, { slug: 'library/book/references' }] }";
 if(original.split(old).length!==2) throw new Error('Unexpected sidebar configuration');
 const marker={tag:'script',content:"if (/^\\/(en\\/)?library\\/book(?:\\/|$)/.test(location.pathname)) document.documentElement.setAttribute('data-tgcv-book','');"};
 writeFileSync(config,original.replace(old,replacement).replace('head: [','head: ['+JSON.stringify(marker)+','+JSON.stringify({tag:'script',attrs:{src:'/assets/book-reading.js',defer:true}})+',').replace("'./src/styles/starlight.css'","'./src/styles/starlight.css', './src/styles/book.css'"));
 console.log(JSON.stringify({status:'PREVIEW_ONLY',root,head,source:manifest.technical_commit,outputs:outputs.size},null,2));
} catch(error) {
 execFileSync('git',['worktree','remove','--force',root],{cwd:repo});
 throw error;
}
