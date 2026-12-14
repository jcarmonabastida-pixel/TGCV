import {createRequire} from 'node:module'
const require=createRequire(process.cwd()+'/package.json')
const {chromium,firefox,webkit}=require('playwright')
import {base,dir,server,setControl} from './server.mjs'
import fs from 'node:fs'
if(!process.env.TGCV_CHROMIUM_EXECUTABLE)throw Error('Missing approved Chromium')
const browser=await chromium.launch({chromiumSandbox:true,executablePath:process.env.TGCV_CHROMIUM_EXECUTABLE})
console.log(browser.version())
try{
for(const width of [360,1280])for(const lang of ['es','en']){
for(let j=0;j<10;j++)for(const control of (j%2?[false,true]:[true,false])){
setControl(control)
const page=await browser.newPage({viewport:{width,height:900}})
const c=await page.context().newCDPSession(page)
await c.send('Network.enable')
await c.send('Network.setCacheDisabled',{cacheDisabled:true})
await c.send('Network.emulateNetworkConditions',{offline:false,latency:150,downloadThroughput:200000,uploadThroughput:200000})
await c.send('Emulation.setCPUThrottlingRate',{rate:4})
await page.addInitScript(()=>{
window.metrics={lcp:0,cls:0,entries:[]}
for(const type of ['largest-contentful-paint','layout-shift'])new PerformanceObserver(list=>{
for(const e of list.getEntries()){
if(type==='largest-contentful-paint')metrics.lcp=e.startTime
else if(!e.hadRecentInput)metrics.cls+=e.value
metrics.entries.push(e.toJSON())
}
}).observe({type,buffered:true})
})
const external=[]
page.on('request',req=>{if(new URL(req.url()).origin!==base)external.push(true)})
const response=await page.goto(base+(lang==='es'?'/':'/en/'))
if(!response.ok())throw Error('Home unavailable')
if(!control)await page.waitForSelector('#pg-apply',{state:'attached'})
await page.evaluate(()=>document.fonts.ready)
await page.waitForTimeout(500)
const record=await page.evaluate(()=>{const resources=[...performance.getEntriesByType('navigation'),...performance.getEntriesByType('resource')];return {...metrics,bytes:resources.reduce((a,b)=>a+b.encodedBodySize,0),resources:resources.map(r=>r.toJSON())}})
if(external.length || await page.locator('#pg-apply').count()!==Number(!control))throw Error('Unexpected resources or candidate')
let timings=[]
if(!control){
await page.click('#pg-m1')
await page.locator('#pg-profile').waitFor()
timings=await page.evaluate(async j=>{
const samples=[]
for(let n=0;n<3;n++){
const el=document.querySelector('#pg-profile')
el.value=String(1+(j*3+n)%8)
await new Promise(requestAnimationFrame)
const start=performance.now()
el.dispatchEvent(new Event('change',{bubbles:true}))
await new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)))
samples.push(performance.now()-start)
if(document.querySelector('#pg-profile').selectedIndex!==1+(j*3+n)%8||!document.querySelector('.pg .axis'))throw Error('Profile transition failed')
}
return samples
},j)
}
fs.appendFileSync(dir+'timings.jsonl',JSON.stringify({width,lang,control,j,...record,timings})+'\n')
console.log(width,lang,control,j,record.lcp,record.cls,record.bytes,timings)
await page.close()
}
}
}finally{await browser.close();server.close()}
