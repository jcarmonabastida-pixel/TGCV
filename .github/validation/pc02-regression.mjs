import fs from 'node:fs';
import assert from 'node:assert/strict';
const root=new URL('./',import.meta.url);
const c=fs.readFileSync(new URL('collect-evidence.mjs',root),'utf8').replace(/^import .*;\n/gm,'');
const w=fs.readFileSync(new URL('../workflows/tgcv-web-validation.yml',root),'utf8');
const validate=new Function('r',w.slice(w.indexOf('const obj='),w.indexOf('if(!record(r))process.exit(1);'))+'return record(r)');
const run=new Function('fs','execFileSync','createHash','resolve','process',c);
let count=0;
for(const a of ['PASS','FAIL','BLOCKED'])for(const b of ['PASS','FAIL','BLOCKED'])for(const d of ['PASS','FAIL','BLOCKED']){
 const raw={_server:{status:'PASS'}};
 ['chromium','firefox','webkit'].forEach((n,i)=>raw[n]={version:'1.2',launch:'PASS',dom:'PASS',capture:'PASS',close:'PASS',sandbox:'PASS',axe:[a,b,d][i],reason:[a,b,d][i]==='FAIL'?'axe_control_false_positive':null});
 let report;
 const files={'tgcv-synthetic/browser.json':JSON.stringify(raw),'tgcv-browser-install.tsv':'chromium\tPASS\nfirefox\tPASS\nwebkit\tPASS','tgcv-apparmor/prepare':'PASS\n','tgcv-apparmor/cleanup':'PASS\n'};
 const mock={readFileSync:p=>{const k=p.replace('/tmp/','');if(k in files)return files[k];throw Error()},mkdirSync(){},writeFileSync(p,s){report=JSON.parse(s)}};
 const env=Object.fromEntries(['ADMISSION','BASELINE','RUNNER_INFO','NODE_SETUP','DEPENDENCY_INVENTORY','DEPENDENCY_PROVISION','INSTALL_BROWSERS','APPARMOR_PREPARE','APPARMOR_CLEANUP'].map(k=>[k,'success']));
 Object.assign(env,{RUNNER_TEMP:'/tmp',G01:'PASS',G02:'PASS'});
 run(mock,()=>'',()=>{},(...p)=>p.join('/'),{argv:['node','script','candidate','out','a'.repeat(40),'success','success'],env});
 assert.equal(report.controls.G08.status,[a,b,d].includes('FAIL')?'FAIL':[a,b,d].every(x=>x==='PASS')?'PASS':'BLOCKED');
 assert.ok(validate(report));count++;
}
console.log(count+'/27 PASS');
