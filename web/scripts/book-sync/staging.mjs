import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { sha256 } from './assets.mjs';
import { validateCandidate } from './validator.mjs';
import { validateManifestSchema } from './schema-validation.mjs';

export function stageCandidate(outputs,manifest) {
  validateManifestSchema(manifest);
  const check=validateCandidate(manifest.entries,outputs);
  if(check.status!=='PASS') throw new Error(JSON.stringify(check.errors));
  const root=mkdtempSync(join(tmpdir(),'tgcv-book-'));
  try {
    for(const [path,bytes] of outputs) {
      if(!/^web\/(src\/content\/docs\/(en\/)?library\/book\/|public\/assets\/book\/)/.test(path)||path.split('/').some(s=>!s||s==='.'||s==='..')||/[\\\x00-\x1f]/.test(path)) throw new Error('Unsafe staging path: '+path);
      const target=join(root,path);
      mkdirSync(dirname(target),{recursive:true});
      writeFileSync(target,bytes,{flag:'wx'});
      if(sha256(readFileSync(target))!==sha256(bytes)) throw new Error('Staging integrity failure');
    }
    writeFileSync(join(root,'manifest.json'),JSON.stringify(manifest,null,2)+'\n',{flag:'wx'});
    return root;
  } catch(error) { rmSync(root,{recursive:true,force:true}); throw error; }
}
export function assertDeterministic(first,second) {
  if(first.outputs.size!==second.outputs.size||JSON.stringify(first.relations)!==JSON.stringify(second.relations)) throw new Error('Non-deterministic inventory');
  for(const [path,bytes] of first.outputs) if(!second.outputs.get(path)?.equals(bytes)) throw new Error('Non-deterministic output: '+path);
}
