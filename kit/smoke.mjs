import {server,base,setControl} from './server.mjs'
import assert from 'node:assert/strict'
import {createRequire} from 'node:module'
const req=createRequire(process.cwd()+'/package.json')
try{
 const {build}=await import(req.resolve('vite'))
 const result=await build({configFile:false,build:{write:false,lib:{entry:'src/components/playground/view.ts',name:'testPG',formats:['iife']}}})
 assert.match(result[0].output[0].code,/testPG/)
 for(const control of [true,false])for(const path of ['/','/en/']){
 setControl(control)
 const r=await fetch(base+path)
 assert.equal(r.status,200)
 assert.equal(r.headers.get('content-encoding'),'gzip')
 assert.equal((await r.text()).includes('data-app'),!control)
 console.log(path,control?'control':'candidate','gzip OK')
 }
 assert.equal((await fetch(base+'/package.json')).status,404)
}finally{server.close()}
