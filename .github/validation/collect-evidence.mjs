import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
const [candidate,out,expected,setup,browser]=process.argv.slice(2);
let integrity='BLOCKED';
try {
  const git=(...args)=>execFileSync('git',['-C',candidate,...args],{encoding:'utf8'}).trim();
  integrity=git('rev-parse','HEAD')===expected && !git('status','--porcelain')?'PASS':'FAIL';
}catch{}
const report={workflow_sha:process.env.GITHUB_SHA,run_id:process.env.GITHUB_RUN_ID,candidate_sha:expected,mode:'preflight',setup,browser,integrity};
fs.mkdirSync(out,{recursive:true});
fs.writeFileSync(resolve(out,'summary.json'),JSON.stringify(report,null,2));
fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY,'## TGCV Web preflight\n\n'+Object.entries(report).map(([k,v])=>k+': '+v).join('\n\n')+'\n');
if(integrity!=='PASS'||setup!=='success'||browser!=='success')process.exitCode=1;
