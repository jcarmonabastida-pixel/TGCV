import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';
const [candidate,out,expected,setup,browser]=process.argv.slice(2);
const temp=process.env.RUNNER_TEMP;
const exec=(cmd,args)=>execFileSync(cmd,args,{encoding:'utf8',stdio:['ignore','pipe','ignore']}).trim();
const git=(...args)=>exec('git',['-C',candidate,...args]);
const snapshot=()=>{
  const processes=exec('ps',['-eo','pid=,ppid=,stat=,comm=']).split('\n').map(line=>{
    const [pid,ppid,state,...name]=line.trim().split(/\s+/);
    return {pid,ppid,state,name:name.join(' ')};
  }).filter(p=>p.pid!==String(process.pid) && (p.state.startsWith('Z')||/chrome|chromium|firefox|webkit|playwright|pagefind|astro|node/i.test(p.name)));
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
  const diagnostics=[];
  try {
    const initial=JSON.parse(fs.readFileSync(baseline,'utf8'));
    const final=snapshot();
    const previous=new Set(initial.processes.map(p=>p.pid+':'+p.name));
    const added=final.processes.filter(p=>!previous.has(p.pid+':'+p.name));
    const newActive=added.filter(p=>!p.state.startsWith('Z'));
    const recheck=snapshot();
    const persistent=recheck.processes.filter(p=>!previous.has(p.pid+':'+p.name)&&!p.state.startsWith('Z'));
    const zombies=[...new Map([...final.processes,...recheck.processes].filter(p=>p.state.startsWith('Z')).map(p=>[p.pid+':'+p.name,p])).values()].filter(p=>p.state.startsWith('Z')&&!initial.processes.some(q=>q.pid===p.pid&&q.name===p.name&&q.state.startsWith('Z')));
    const portsChanged=JSON.stringify(initial.ports)!==JSON.stringify(final.ports)||JSON.stringify(initial.ports)!==JSON.stringify(recheck.ports);
    const gitClean=[initial,final,recheck].every(s=>s.head===expected&&!s.status&&JSON.stringify(s.hashes)===JSON.stringify(initial.hashes));
    details={gitClean,newRelevantProcesses:added.length,persistentRelevantProcesses:persistent.length,newZombies:zombies.length,portsChanged};
    integrity=gitClean&&!persistent.length&&!zombies.length&&!portsChanged?'PASS':'FAIL';
    if(!gitClean) diagnostics.push('candidate_integrity_changed');
    if(persistent.length) diagnostics.push('persistent_processes');
    if(zombies.length) diagnostics.push('new_zombies');
    if(portsChanged) diagnostics.push('ports_changed');
  }catch{diagnostics.push('integrity_snapshot_unavailable');}
  const read=(name,fallback)=>{try{return JSON.parse(fs.readFileSync(resolve(temp,name),'utf8'));}catch{return fallback;}};
  const status=v=>['PASS','FAIL','BLOCKED'].includes(v)?v:'BLOCKED';
  const step=v=>v==='success'?'PASS':v==='failure'?'FAIL':'BLOCKED';
  const combine=values=>values.includes('FAIL')?'FAIL':values.every(v=>v==='PASS')?'PASS':'BLOCKED';
  const engines=['chromium','firefox','webkit'];
  const raw=read('tgcv-synthetic/browser.json',{});
  for(const [key,prefix] of [['userns','runner_userns_'],['apparmorUserns','runner_apparmor_userns_']]){
    const value=raw._runnerRestrictions?.[key];
    if(['enabled','disabled','unknown'].includes(value)) diagnostics.push(prefix+value);
  }
  const syntheticServerStatus=status(raw._server?.status);
  if(raw._server?.reason==='server_start_or_runtime_failed'||raw._server?.reason==='server_cleanup_failed') diagnostics.push(raw._server.reason);
  else if(syntheticServerStatus==='BLOCKED') diagnostics.push('synthetic_server_report_unavailable');
  const stageAllowed={"launch":["installation_unconfirmed","chromium_apparmor","launch_failed","chromium_sandbox_restriction","chromium_permission_denied","chromium_executable_missing","chromium_library_missing","chromium_launch_timeout","chromium_launch_unknown"],"sandbox":["sandbox_disabled","sandbox_unconfirmed"],"dom":["dom_failed","session_failed"],"capture":["capture_failed"],"axe":["axe_fixture_invalid","axe_violation_missing","axe_control_false_positive","axe_execution_failed"],"close":["close_failed"]};
  const validStage=(engine,stage,cause,state)=>Object.hasOwn(stageAllowed,stage)&&stageAllowed[stage].includes(cause)&&(!cause.startsWith('chromium_')||engine==='chromium')&&(stage!=='sandbox'||engine==='chromium')&&state===(['installation_unconfirmed','chromium_apparmor','sandbox_unconfirmed'].includes(cause)?'BLOCKED':'FAIL');
  const browsers=Object.fromEntries(engines.map(name=>{
    const v=raw[name]??{};
    return [name,{version:typeof v.version==='string'&&/^[0-9.]{1,40}$/.test(v.version)?v.version:null,...Object.fromEntries(['launch','dom','capture','axe','close'].map(k=>[k,status(v[k])])),sandbox:name==='chromium'?status(v.sandbox):'NOT_APPLICABLE',stageReasons:Object.fromEntries(Object.entries(v.stageReasons??{}).filter(([k,s])=>validStage(name,k,s,v[k]))),reason:(!String(v.reason).startsWith('chromium_')||name==='chromium')&&['launch_failed','session_failed','installation_unconfirmed','chromium_apparmor','chromium_sandbox_restriction','chromium_permission_denied','chromium_executable_missing','chromium_library_missing','chromium_launch_timeout','chromium_launch_unknown','axe_fixture_invalid','axe_violation_missing','axe_control_false_positive','axe_execution_failed'].includes(v.reason)?v.reason:null}];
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
  const initialG01=status(process.env.G01);
  const initialG02=status(process.env.G02);
  const runnerInfo=step(process.env.RUNNER_INFO);
  const nodeSetup=step(process.env.NODE_SETUP);
  const dependencyInventory=step(process.env.DEPENDENCY_INVENTORY);
  const dependencyProvision=step(process.env.DEPENDENCY_PROVISION);
  const browserInstall=step(process.env.INSTALL_BROWSERS);
  const setupStatus=step(setup);
  const browserStatus=step(browser);
  const marker=name=>{try{return fs.readFileSync(resolve(temp,'tgcv-apparmor',name),'utf8')==='PASS\n'?'PASS':'FAIL';}catch{return 'BLOCKED';}};
  const apparmorPrepare=combine([step(process.env.APPARMOR_PREPARE),marker('prepare')]);
  const apparmorCleanup=combine([step(process.env.APPARMOR_CLEANUP),marker('cleanup')]);
  diagnostics.push('apparmor_prepare_'+apparmorPrepare.toLowerCase(),'apparmor_cleanup_'+apparmorCleanup.toLowerCase());
  if(initialG01!=='PASS') diagnostics.push('g01_admission_unconfirmed');
  if(initialG02!=='PASS') diagnostics.push('g02_request_unconfirmed');
  if(runnerInfo!=='PASS') diagnostics.push('runner_validation_failed');
  if(nodeSetup!=='PASS') diagnostics.push('node_setup_failed');
  if(setupStatus!=='PASS') diagnostics.push('candidate_setup_failed');
  if(dependencyInventory!=='PASS') diagnostics.push('dependency_inventory_incomplete');
  if(dependencyProvision!=='PASS') diagnostics.push('dependency_provision_incomplete');
  if(browserInstall!=='PASS') diagnostics.push('browser_installation_incomplete');
  if(browserStatus!=='PASS') diagnostics.push('browser_preflight_incomplete');
  const controls={
    G01:{status:initialG01==='PASS'?'BLOCKED':initialG01,reason:'External activation and interference verification required'},
    G02:{status:combine([admission,initialG02,step(process.env.BASELINE)]),reason:'Request and candidate baseline; human authorization checked separately'},
    G03:{status:combine([runnerInfo,nodeSetup,setupStatus]),reason:'Strict installation and version checks'},
    G04:{status:combine([browserInstall,...Object.values(installations)]),reason:'Per-engine installation'},
    G05:{status:combine([apparmorPrepare,browsers.chromium.launch,browsers.chromium.sandbox,browsers.chromium.close]),reason:'Chromium launch and sandbox diagnostic'},
    G06:{status:combine(['firefox','webkit'].flatMap(n=>[browsers[n].launch,browsers[n].close])),reason:'Firefox and WebKit launch and close'},
    G07:{status:combine([syntheticServerStatus,...engines.flatMap(n=>[browsers[n].dom,browsers[n].capture])]),reason:'Synthetic HTTP, DOM, JavaScript and capture'},
    G08:{status:combine(engines.map(n=>browsers[n].axe)),reason:'Deliberate accessibility violation'},
    G09:{status:combine([integrity,apparmorCleanup]),reason:'Candidate integrity and runner hygiene'},
    G10:{status:'BLOCKED',reason:'Artifact upload and custody require external verification'}
  };
  const counts=Object.fromEntries(['PASS','FAIL','BLOCKED'].map(s=>[s,Object.values(controls).filter(c=>c.status===s).length]));
  const safeSha=v=>/^[a-f0-9]{40}$/.test(v??'')?v:null;
  const safeNumber=v=>/^\d+$/.test(v??'')?v:null;
  const safeDuration=v=>{const n=Number(v);return /^\d+$/.test(v)&&Number.isSafeInteger(n)&&n>=0&&n<=7200?n:null;};
  const setupSeconds=(()=>{try{return safeDuration(fs.readFileSync(resolve(temp,'tgcv-setup-seconds.txt'),'utf8').trim());}catch{return null;}})();
  const browserSeconds={};
  try { for(const line of fs.readFileSync(resolve(temp,'tgcv-browser-seconds.tsv'),'utf8').trim().split('\n')){const [name,n]=line.split('\t');if(engines.includes(name))browserSeconds[name]=safeDuration(n);} }catch{}
  const startedAt=(()=>{try{const v=fs.readFileSync(resolve(temp,'tgcv-start.txt'),'utf8').trim();return /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/.test(v)?v:null;}catch{return null;}})();
  const report={workflow_sha:safeSha(process.env.GITHUB_SHA),workflow_ref:'web/pt0-validation',run_id:safeNumber(process.env.GITHUB_RUN_ID),run_attempt:safeNumber(process.env.GITHUB_RUN_ATTEMPT),request_id:process.env.REQUEST_ID==='PT0-WEB-CI-004'?'PT0-WEB-CI-004':null,candidate_branch:'strategy/tgcv-web-master',candidate_sha:safeSha(expected),mode:'preflight',runner:'ubuntu-24.04',versions,installations,browsers,synthetic_server:{status:syntheticServerStatus,reason:['server_start_or_runtime_failed','server_cleanup_failed'].includes(raw._server?.reason)?raw._server.reason:null},controls,counts,integrity_details:details,diagnostics:[...new Set(diagnostics)],timings:{started_at_utc:startedAt,setup_seconds:setupSeconds,browser_install_seconds:browserSeconds},step_outcomes:{admission,baseline:step(process.env.BASELINE),runner_info:runnerInfo,node_setup:nodeSetup,setup:setupStatus,dependency_inventory:dependencyInventory,dependency_provision:dependencyProvision,install_browsers:browserInstall,browser:browserStatus},custody:{retention_days:30,public_files:['summary.json'],synthetic_captures:'not transferred pending explicit authorization'}};
  fs.mkdirSync(out,{recursive:true});
  fs.writeFileSync(resolve(out,'summary.json'),JSON.stringify(report,null,2));
  if(process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY,'## TGCV Web preflight\n\n'+
    'PASS: '+counts.PASS+' | FAIL: '+counts.FAIL+' | BLOCKED: '+counts.BLOCKED+'\n\n'+
    '| Control | Status | Reason |\n|---|---|---|\n'+Object.entries(controls).map(([k,v])=>'| '+k+' | '+v.status+' | '+v.reason+' |').join('\n')+'\n\n'+
    'External review of G01 and G10 is required. Synthetic captures are not uploaded.\n');
  if(Object.entries(controls).some(([k,v])=>!['G01','G10'].includes(k)&&v.status!=='PASS')||admission!=='PASS'||browser!=='success')process.exitCode=1;
}
