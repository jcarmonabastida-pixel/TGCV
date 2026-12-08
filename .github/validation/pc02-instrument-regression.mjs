import fs from 'node:fs';
import assert from 'node:assert/strict';
const c=fs.readFileSync(new URL('./browser-preflight.mjs',import.meta.url),'utf8');
const block=c.slice(c.indexOf('      try {\n        const button=page.locator'),c.indexOf('\n    }\n  } catch (error)'));
const fn=new Function('page','AxeBuilder','result','return (async()=>{'+block+'})()');
for(const [name,valid,matched,fp,err,status,reason] of [['normal',true,true,false,false,'PASS',null],['missing',true,false,false,false,'FAIL','axe_violation_missing'],['false positive',true,true,true,false,'FAIL','axe_control_false_positive'],['invalid',false,true,false,false,'FAIL','axe_fixture_invalid'],['exception',true,true,false,true,'FAIL','axe_execution_failed']]){
 let calls=0,label=null;
 const button={count:async()=>1,isVisible:async()=>true,getAttribute:async()=>label,evaluate:async(f,args)=>{if(args)return matched;if(String(f).includes('setAttribute')){label='Synthetic control';return}return valid}};
 class AxeBuilder{async analyze(){if(err)throw Error();return {violations:++calls===1?[{id:'button-name',nodes:[{target:['button'] }]}]:fp?[{id:'button-name'}]:[]}}}
 const result={reason:null};await fn({locator:()=>button},AxeBuilder,result);
 assert.equal(result.axe,status);assert.equal(result.reason,reason);console.log(name+': PASS');
}
console.log('5/5 PASS');
