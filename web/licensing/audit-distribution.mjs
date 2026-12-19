import {readFileSync,readdirSync,writeFileSync} from 'node:fs';
import {join,resolve,relative} from 'node:path';
import {createHash} from 'node:crypto';
const hash=b=>createHash('sha256').update(b).digest('hex');
const root=process.cwd();
const inv=JSON.parse(readFileSync('licensing/inventory.json','utf8'));
if(process.argv[2]==='--check-notices'){
 for(const c of inv.components){
  if(!c.noticeVerified || hash(readFileSync(c.noticePath))!==c.noticeSha256) throw Error('Notice integrity: '+c.name);
 }
 console.log('Notice integrity PASS');
}else{
 const files=[];
 function walk(dir){for(const e of readdirSync(dir,{withFileTypes:true})){
  const p=join(dir,e.name);if(e.isDirectory())walk(p);else if(e.isFile()){
   const b=readFileSync(p);const wasm=b.subarray(0,4).equals(Buffer.from([0,97,115,109]));
   files.push({path:relative(root,p),bytes:b.length,sha256:hash(b),wasm,compressedPagefindCandidate:/wasm.*\.pagefind$/.test(e.name)});
  }
 }}
 walk('dist');
 writeFileSync(resolve(process.argv[2]),JSON.stringify({lockSha256:hash(readFileSync('package-lock.json')),files},null,2)+'\n');
}
