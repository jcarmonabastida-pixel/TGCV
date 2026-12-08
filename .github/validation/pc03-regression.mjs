import fs from 'node:fs';
import assert from 'node:assert/strict';
const read=p=>fs.readFileSync(new URL(p,import.meta.url),'utf8');
const c=read('./collect-evidence.mjs').replace(/^import .*;\n/gm,'');
const w=read('../workflows/tgcv-web-validation.yml');
const validate=new Function('r',w.slice(w.indexOf('const obj='),w.indexOf('if(!record(r))process.exit(1);'))+'return record(r)');
const run=new Function('fs','execFileSync','createHash','resolve','process',c);
for(const [name,states,stageReasons,n] of [['multiple',{capture:'FAIL',axe:'FAIL',close:'FAIL'},{capture:'capture_failed',axe:'axe_execution_failed',close:'close_failed'},3],['unknown',{dom:'FAIL'},{dom:'raw secret'},0],['wrong stage',{dom:'FAIL'},{dom:'close_failed'},0],['pass conflict',{dom:'PASS'},{dom:'dom_failed'},0],['sandbox',{sandbox:'BLOCKED'},{sandbox:'sandbox_unconfirmed'},1],['installation',{launch:'BLOCKED'},{launch:'installation_unconfirmed'},1]]){
 const raw={_server:{status:'PASS'}};
 for(const e of ['chromium','firefox','webkit'])raw[e]={launch:'PASS',dom:'PASS',capture:'PASS',axe:'PASS',close:'PASS',sandbox:'PASS'};
 Object.assign(raw.chromium,states,{stageReasons});let report;
 const mock={readFileSync:p=>{if(p.endsWith('browser.json'))return JSON.stringify(raw);throw Error()},mkdirSync(){},writeFileSync(p,s){report=JSON.parse(s)}};
 run(mock,()=>'',()=>{},(...p)=>p.join('/'),{argv:['node','script','candidate','out','a'.repeat(40),'success','success'],env:{RUNNER_TEMP:'/tmp'}});
 assert.equal(Object.keys(report.browsers.chromium.stageReasons).length,n);assert.ok(validate(report));
 report.browsers.chromium.stageReasons.dom='raw secret';assert.ok(!validate(report));console.log(name+': PASS');
}
const source=read('./browser-preflight.mjs');
const block=source.slice(source.indexOf('for (const [name, engine]'),source.indexOf('\n } catch { serverFailure'));
const preflight=new Function('chromium','firefox','webkit','installed','process','results','fs','resolve','out','AxeBuilder','classifyLaunch','runnerRestrictions','return (async()=>{'+block+'})()');
for(const scenario of ['multiple','dom','install','launch','apparmor','sandbox']){
 const results={};
 const page={goto:async()=>({status:()=>scenario==='dom'?500:200}),url:()=> 'http://127.0.0.1:4322/',locator:()=>({textContent:async()=> 'Test',count:async()=>1,isVisible:async()=>true,evaluate:async()=>true}),evaluate:async()=>4,screenshot:async()=>{if(scenario==='multiple')throw Error()}};
 const engine={launch:async()=>{if(scenario==='launch')throw Error();return {version:()=> '1',newBrowserCDPSession:async()=>({send:async()=>({arguments:['--no-sandbox']}),detach:async()=>{}}),newPage:async()=>page,close:async()=>{if(scenario==='multiple')throw Error()}}}};
 class Axe{async analyze(){throw Error()}}
 await preflight(engine,engine,engine,new Set(scenario==='install'?[]:['chromium','firefox','webkit']),{env:{TGCV_APPARMOR_PREPARE:scenario==='apparmor'?'failure':'success'}},results,{writeFileSync(){}},(...p)=>p.join('/'),'/tmp',Axe,()=> 'chromium_launch_unknown',()=>({}));
 const [name,expected]=scenario==='multiple'?['firefox',{capture:'capture_failed',axe:'axe_execution_failed',close:'close_failed'}]:scenario==='dom'?['firefox',{dom:'dom_failed'}]:scenario==='install'?['chromium',{launch:'installation_unconfirmed'}]:scenario==='launch'?['chromium',{launch:'chromium_launch_unknown'}]:scenario==='apparmor'?['chromium',{launch:'chromium_apparmor'}]:['chromium',{sandbox:'sandbox_disabled'}];
 const actual=results[name].stageReasons;assert.equal(Object.keys(actual).length,Object.keys(expected).length);for(const [k,v] of Object.entries(expected))assert.equal(actual[k],v);console.log(scenario+': PASS');
}
console.log('12/12 PASS');
