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
  const report={workflow_sha:process.env.GITHUB_SHA,run_id:process.env.GITHUB_RUN_ID,candidate_sha:expected,mode:'preflight',setup,browser,integrity,integrity_details:details};
  fs.mkdirSync(out,{recursive:true});
  fs.writeFileSync(resolve(out,'summary.json'),JSON.stringify(report,null,2));
  fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY,'## TGCV Web preflight\n\n'+Object.entries(report).map(([k,v])=>k+': '+JSON.stringify(v)).join('\n\n')+'\n');
  if(integrity!=='PASS'||setup!=='success'||browser!=='success')process.exitCode=1;
}
