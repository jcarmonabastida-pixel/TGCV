// Run from the web directory of the PT5.1 private preview accepted visually by Dirección.
// Captures illustrations, not a QA suite.
import { mkdirSync, writeFileSync, readFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';
const out = resolve(process.argv[2] ?? 'guide-captures');
const url = process.argv[3] ?? 'http://127.0.0.1:4322';
const tree = execFileSync('git',['rev-parse','HEAD:web'],{encoding:'utf8'}).trim();
const candidate = execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim();
if (candidate !== 'b6271824efa56fc9713a01a1a984d9f1d902521f') throw new Error('Expected PT5.1 visually accepted candidate');
const require = createRequire(join(process.cwd(),'package.json'));
const { firefox } = require('playwright');
mkdirSync(out,{recursive:true});
const browser = await firefox.launch({headless:true});
const files = [];
const check = async (control, value) => {
  await control.waitFor({state:'visible'});
  await control.page().waitForFunction(({sel,value}) => document.querySelector(sel)?.textContent?.trim() === value, {sel:await control.evaluate(el=>'[data-diamond-metric="'+el.dataset.diamondMetric+'"]'),value});
};
try {
  for (const lang of ['es','en']) {
    const path = lang==='es'?'/experimenta/':'/en/experiment/';
    const label=(es,en)=>lang==='es'?es:en;
    const context=await browser.newContext({viewport:{width:1440,height:900},deviceScaleFactor:1,colorScheme:'dark',reducedMotion:'reduce'});
    try {
      await context.addInitScript(() => { localStorage.setItem('starlight-theme', 'dark'); });
      const page=await context.newPage();
      const work=page.locator('[data-region="work"]');
      const inspector=page.locator('[data-region="context"]');
      const dialog=page.getByRole('dialog');
      const phase=async name=>page.getByRole('button',{name,exact:true}).click();
      const tool=async index=>page.locator('[data-region=instruments] nav button[data-index="'+index+'"]').click();
      const open=async key=>{
        await page.goto(url+path);
        await page.locator('[data-case="'+key+'"]').click();
      };
      const shot=async(name,loc)=>{
        await loc.waitFor({state:'visible'});
        await page.evaluate(()=>document.fonts.ready);
        await page.waitForFunction(()=>document.documentElement.dataset.theme === 'dark');
        const file=lang+'-'+name+'.dark.png';
        await loc.screenshot({path:join(out,file),animations:'disabled',scale:'css'});
        files.push({file,sha256:createHash('sha256').update(readFileSync(join(out,file))).digest('hex')});
        console.log('CAPTURE',file);
      };
      await page.goto(url+path);
      await shot('entrada',page.locator('.pt4-entrance'));
      await page.locator('[data-case="diamond"]').click();
      await tool(1);
      await work.locator('[data-editor-key="diamond-control"]').click();
      await dialog.locator('[data-editor-confirm]').click();
      await dialog.waitFor({state:'hidden'});
      await check(work.locator('[data-diamond-metric="states"]'),'4');
      await check(work.locator('[data-diamond-metric="paths"]'),'2');
      await shot('diamond',work);
      await tool(2);
      const route=work.getByRole('button',{name:'A → C → D',exact:true});
      await route.click();
      await shot('explore',work);
      await inspector.getByRole('button',{name:label('Abrir Realizar','Open Realize'),exact:true}).click();
      await work.locator('[data-trace-status="COMPLETED"]').waitFor({state:'visible'});
      await shot('trace',work);
      await open('clinic');
      await phase('DECIDE');
      await work.locator('.pt4-evaluation-matrix').waitFor({state:'visible'});
      await shot('clinic-matrix',work.locator('.pt4-evaluation-matrix'));
      await phase('LEARN');
      const indicators=work.locator('[data-clinic-indicators]');
      await indicators.waitFor({state:'visible'});
      await indicators.getByRole('combobox').selectOption('patients');
      await indicators.getByRole('button',{name:label('Demoras','Delays'),exact:true}).click();
      await shot('clinic-indicators',indicators);
      await open('workspace');
      const create=page.locator('form[data-command="createOwn"]');
      await create.getByRole('textbox').fill(label('Ejemplo de coordinación','Coordination example'));
      await create.getByRole('button').click();
      const names=[label('Equipo operativo','Operations team'),label('Equipo de coordinación','Coordination team')];
      for(const [i,key] of ['first-actor','add-element'].entries()){
        await work.locator('[data-editor-key="'+key+'"]').click();
        await dialog.getByRole('textbox',{name:label('Nombre','Name'),exact:true}).fill(names[i]);
        await dialog.locator('[data-editor-confirm]').click();
        await dialog.waitFor({state:'hidden'});
      }
      await work.locator('[data-editor-key="add-relation"]').click();
      await dialog.getByRole('combobox',{name:label('Origen','Source'),exact:true}).selectOption({label:names[0]});
      await dialog.getByRole('combobox',{name:label('Destino','Target'),exact:true}).selectOption({label:names[1]});
      await dialog.getByRole('textbox',{name:label('Relación','Relationship'),exact:true}).fill(label('coordinación','coordination'));
      await dialog.locator('[data-editor-confirm]').click();
      await dialog.waitFor({state:'hidden'});
      await work.locator('svg [data-vsm-relation]').waitFor({state:'visible'});
      await shot('own',work);
    } finally {await context.close();}
  }
} finally { await browser.close(); }
if (files.length !== 14 || new Set(files.map(x=>x.file)).size !== 14) throw new Error('Expected fourteen unique captures');
writeFileSync(join(out,'manifest.json'),JSON.stringify({candidate,accepted:candidate,webTree:tree,browser:browser.version(),viewport:'1440x900',scope:'PT5.1 guide dark theme captures',theme:'dark',files},null,2)+'\n');
console.log('Complete:',files.length,'captures',out);
