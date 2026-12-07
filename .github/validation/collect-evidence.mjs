import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';
const [candidate,out,expected,setup,browser]=process.argv.slice(2);
const temp=process.env.RUNNER_TEMP;
const exec=(cmd,args)=>execFileSync(cmd,args,{encoding:'utf8'}).trim();
const git=(...args)=>exec('git',['-C',candidate,...args]);
const snapshot=()=>{
  const processes=exec('ps',['-eo','pid=,ppid=,stat=,comm=']).split('\n').map(line=>{
    const [pid,ppid,state,...name]=line.trim().split(/\s+/);
    return {pid,ppid,state,name:name.join(' ')};
  }).filter(p=>p.state.startsWith('Z')||/chrome|chromium|firefox|webkit|playwright|pagefind|astro|node/i.test(p.name));
  const ports=exec('ss',['-H','-lntu']).split('\n').filter(Boolean).map(line=>{
    const fields=line.trim().split(/\s+/);
    return fields[0]+' '+fields[4];
  }).sort();
  const hashes=Object.fromEntries(['package.json','package-lock.json'].map(name=>[name,createHash('sha256').update(fs.readFileSync(resolve(candidate,'web',name))).digest('hex')]));
  return {head:git('rev-parse','HEAD'),status:git('status','--porcelain'),hashes,processes,ports};
};
const baseline=resolve(temp,'tgcv-integrity-baseline.json');
if(out==='baseline'){
  const initial=snapshot();
  if(initial.head!==expected||initial.status) throw Error('Initial candidate integrity failure');
  fs.writeFileSync(baseline,JSON.stringify(initial));
} else {
  let integrity='BLOCKED',details={};
  try {
    const initial=JSON.parse(fs.readFileSync(baseline,'utf8'));
    const final=snapshot();
    const previous=new Set(initial.processes.map(p=>p.pid+':'+p.name));
    const added=final.processes.filter(p=>!previous.has(p.pid+':'+p.name));
    const zombies=final.processes.filter(p=>p.state.startsWith('Z')&&!initial.processes.some(q=>q.pid===p.pid&&q.name===p.name&&q.state.startsWith('Z')));
    const portsChanged=JSON.stringify(initial.ports)!==JSON.stringify(final.ports);
    const gitClean=initial.head===expected&&final.head===expected&&!initial.status&&!final.status&&JSON.stringify(initial.hashes)===JSON.stringify(final.hashes);
    details={gitClean,newRelevantProcesses:added.length,newZombies:zombies.length,portsChanged};
    integrity=gitClean&&!added.length&&!zombies.length&&!portsChanged?'PASS':'FAIL';
  }catch{}
  const read=(name,fallback)=>{try{return JSON.parse(fs.readFileSync(resolve(temp,name),'utf8'));}catch{return fallback;}};
  const status=v=>['PASS','FAIL','BLOCKED'].includes(v)?v:'BLOCKED';
  const step=v=>v==='success'?'PASS':v==='failure'?'FAIL':'BLOCKED';
  const combine=values=>values.includes('FAIL')?'FAIL':values.every(v=>v==='PASS')?'PASS':'BLOCKED';
  const engines=['chromium','firefox','webkit'];
  const raw=read('tgcv-synthetic/browser.json',{});
  const browsers=Object.fromEntries(engines.map(name=>{
    const v=raw[name]??{};
    return [name,{version:typeof v.version==='string'&&/^[0-9.]{1,40}$/.test(v.version)?v.version:null,...Object.fromEntries(['launch','dom','capture','axe','close'].map(k=>[k,status(v[k])])),sandbox:name==='chromium'?status(v.sandbox):'NOT_APPLICABLE'}];
  }));
  const installations=Object.fromEntries(engines.map(n=>[n,'BLOCKED']));
  try {
    for(const line of fs.readFileSync(resolve(temp,'tgcv-browser-install.tsv'),'utf8').trim().split('\n')){
      const [name,value]=line.split('\t');
      if(engines.includes(name)) installations[name]=status(value);
    }
  }catch{}
  const rawVersions=read('tgcv-versions.json',{});
  const versions=Object.fromEntries(['node','npm','platform','arch','astro','@playwright/test','playwright','axe-core','@axe-core/playwright'].filter(k=>typeof rawVersions[k]==='string'&&/^[a-zA-Z0-9.]{1,40}$/.test(rawVersions[k])).map(k=>[k,rawVersions[k]]));
  const admission=step(process.env.ADMISSION);
  const controls={
    G01:{status:admission==='PASS'?'BLOCKED':admission,reason:'External activation and interference verification required'},
    G02:{status:combine([admission,step(process.env.BASELINE)]),reason:'Request and candidate baseline; human authorization checked separately'},
    G03:{status:step(setup),reason:'Strict installation and version checks'},
    G04:{status:combine(Object.values(installations)),reason:'Per-engine installation'},
    G05:{status:combine([browsers.chromium.launch,browsers.chromium.sandbox]),reason:'Chromium launch and sandbox diagnostic'},
    G06:{status:combine(['firefox','webkit'].flatMap(n=>[browsers[n].launch,browsers[n].close])),reason:'Firefox and WebKit launch and close'},
    G07:{status:combine(engines.flatMap(n=>[browsers[n].dom,browsers[n].capture])),reason:'Synthetic DOM, JavaScript and capture'},
    G08:{status:combine(engines.map(n=>browsers[n].axe)),reason:'Deliberate accessibility violation'},
    G09:{status:integrity,reason:'Candidate integrity and runner hygiene'},
    G10:{status:'BLOCKED',reason:'Artifact upload and custody require external verification'}
  };
  const counts=Object.fromEntries(['PASS','FAIL','BLOCKED'].map(s=>[s,Object.values(controls).filter(c=>c.status===s).length]));
  const safeSha=v=>/^[a-f0-9]{40}$/.test(v??'')?v:null;
  const safeNumber=v=>/^\d+$/.test(v??'')?v:null;
  const report={workflow_sha:safeSha(process.env.GITHUB_SHA),workflow_ref:'web/pt0-validation',run_id:safeNumber(process.env.GITHUB_RUN_ID),run_attempt:safeNumber(process.env.GITHUB_RUN_ATTEMPT),request_id:process.env.REQUEST_ID==='PT0-WEB-CI-001'?'PT0-WEB-CI-001':null,candidate_branch:'strategy/tgcv-web-master',candidate_sha:safeSha(expected),mode:'preflight',runner:'ubuntu-24.04',versions,installations,browsers,controls,counts,integrity_details:details,custody:{retention_days:30,public_files:['summary.json'],synthetic_captures:'not transferred pending explicit authorization'}};
  fs.mkdirSync(out,{recursive:true});
  fs.writeFileSync(resolve(out,'summary.json'),JSON.stringify(report,null,2));
  fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY,'## TGCV Web preflight\n\n'+
    'PASS: '+counts.PASS+' | FAIL: '+counts.FAIL+' | BLOCKED: '+counts.BLOCKED+'\n\n'+
    '| Control | Status | Reason |\n|---|---|---|\n'+Object.entries(controls).map(([k,v])=>'| '+k+' | '+v.status+' | '+v.reason+' |').join('\n')+'\n\n'+
    'External review of G01 and G10 is required. Synthetic captures are not uploaded.\n');
  if(Object.entries(controls).some(([k,v])=>!['G01','G10'].includes(k)&&v.status!=='PASS')||admission!=='PASS'||browser!=='success')process.exitCode=1;
}
