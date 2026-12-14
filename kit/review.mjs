import {createRequire} from 'node:module'
const require=createRequire(process.cwd()+'/package.json')
const {chromium,firefox,webkit}=require('playwright')
const {build}=await import(require.resolve('vite'))
import {server,base,dir} from './server.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
const result=await build({configFile:false,build:{write:false,lib:{entry:'src/components/playground/view.ts',name:'testPG',formats:['iife']}}})
const code=result[0].output[0].code
const catalog=JSON.parse(fs.readFileSync('src/components/playground/catalog.json'))
try{
for(const engine of [chromium,firefox,webkit]){
if(!process.env.TGCV_CHROMIUM_EXECUTABLE)throw Error('Missing approved Chromium')
const browser=await engine.launch({chromiumSandbox:true,executablePath:engine===chromium?process.env.TGCV_CHROMIUM_EXECUTABLE:undefined})
console.log(engine.name(),browser.version())
try{
for(const lang of ['es','en']){
 const p=await browser.newPage({reducedMotion:'reduce'})
 const label=lang==='es'?'Sin intento de despliegue':'No deployment attempt'
 await p.goto(base+(lang==='es'?'/':'/en/'))
 await p.waitForSelector('#pg-p1')
 const pg=p.locator('.pg')
 const click=id=>p.click('#pg-'+id)
 const capture=async (name)=>{
 const layout=await pg.evaluate(el=>[document.documentElement.scrollWidth,innerWidth,...[...el.querySelectorAll('button,.pg-selected,.mini')].filter(el=>el.clientWidth && el.scrollWidth>el.clientWidth+1).map(el=>el.id||el.className)])
 assert.equal(layout[0],layout[1]);assert.equal(layout.length,2,JSON.stringify(layout))
 await pg.screenshot({path:dir+name+'.png'})
 }
 for(const width of [320,360,768,1280]){
 await p.setViewportSize({width,height:900})
 const name=engine.name()+'-'+lang+'-'+width
 await click('reset');await click('p1');await click('compare')
 assert.equal(await pg.locator('#pg-p1').textContent(),label)
 assert.ok((await pg.locator('.mini').nth(1).textContent()).includes(label))
 await capture(name+'-guide')
 await click('m1');await pg.locator('summary').click()
 assert.ok((await pg.locator('details').textContent()).includes(label))
 await capture(name+'-profile')
 await click('m2')
 assert.ok((await pg.locator('#pg-restore').textContent()).includes(label))
 await capture(name+'-free')
 console.log(name,'OBS02 PASS')
 }
 await p.setViewportSize({width:lang==='es'?1280:320,height:900})
 await p.addScriptTag({content:code})
 await p.addScriptTag({path:'node_modules/axe-core/axe.min.js'})
 await p.evaluate(async catalog=>{
 const root=document.querySelector('.pg')
 const app=root.querySelector('[data-app]')
 app.replaceWith(app.cloneNode(false))
 const h={alternative:false,d2:false,interference:false,s3:true}
 const source=structuredClone(catalog)
 let fault=''
 const calculate=k=>{
 if(fault==='calculator')throw Error('offline')
 return {before:[],after:k===2?null:k?['TAU-FOCAL']:[],delta:fault==='invalid'?0:k===2?null:k}
 }
 await testPG.mount(root,calculate,source,h)
 window.inject=kind=>{
 fault=kind
 for(const key of Object.keys(h))h[key]=key==='s3'?kind!==key:kind===key
 Object.assign(source,structuredClone(catalog))
 if(kind==='structure')source.structure.arms[1][6]=0
 if(kind==='integrity')source.schemaVersion=2
 if(kind==='duplicate')source.rows.push(source.rows[0])
 if(kind==='inverted')source.rows[0].upper=-1
 }
 },catalog)
 await click('p1');await pg.locator('summary').click()
 for(const kind of ['integrity','duplicate','inverted','alternative','interference','d2','s3','structure','invalid','calculator']){
 await click('compare')
 assert.equal(await pg.locator('.mini').count(),3)
 await p.evaluate(kind=>{window.inject(kind);document.querySelector('#pg-s3').click()},kind)
 const name=engine.name()+'-'+lang+'-'+kind
 const snap=await pg.ariaSnapshot()
 fs.writeFileSync(dir+name+'.txt',snap)
 const compromised=['structure','invalid'].includes(kind)
 assert.equal(await pg.locator('.pair').count(),compromised?0:1)
 if(compromised)assert.doesNotMatch(snap,/\+1 |1 accesible|1 accessible|0 accesibles|0 accessible/)
 else assert.match(snap,/\+1 /)
 if(kind==='calculator'){
 assert.match(snap,/0[.,]003978/)
 assert.match(snap,/precalculadas|Precomputed/)
 }else{
 assert.equal(await pg.locator('.axis,table,.mini,#pg-contrast,#pg-compare').count(),0)
 assert.doesNotMatch(await pg.textContent(),/[.,]\d{6}/)
 assert.doesNotMatch(snap,/[.,]\d{6}/)
 assert.match(snap,kind==='s3'?/Medición insuficiente|Insufficient measurement/:['alternative','interference','d2'].includes(kind)?/Atribución no identificada|Attribution not identified/:/verificar la fuente|could not be verified/)
 }
 if(['integrity','s3','alternative','structure','calculator'].includes(kind)){
 await capture(name)
 const violations=await p.evaluate(async()=> (await axe.run(document.querySelector('.pg'),{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.map(r=>r.id))
 assert.deepEqual(violations,[])
 }
 await p.evaluate(()=>window.inject(''))
 if(kind==='calculator')await click('s2')
 else await click('retry')
 await pg.locator('table').waitFor()
 assert.match(await pg.ariaSnapshot(),/0[.,]003978/)
 assert.equal(await pg.locator('.pair').count(),1)
 if(kind==='structure')await capture(name+'-recovered')
 console.log(name,'OBS01 PASS')
 }
 await p.close()
}
}finally{await browser.close()}
}
}finally{server.close()}
