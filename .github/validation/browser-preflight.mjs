import { createRequire } from 'node:module';
import { resolve } from 'node:path';
import fs from 'node:fs';
const require = createRequire(resolve(process.argv[2], 'package.json'));
const { chromium, firefox, webkit } = require('@playwright/test');
const { AxeBuilder } = require('@axe-core/playwright');
const results = {};
const out = process.argv[3];
fs.mkdirSync(out,{recursive:true});
for (const [name,engine] of Object.entries({chromium,firefox,webkit})) {
  let browser;
  try {
    browser = await engine.launch({headless:true,...(name==='chromium'?{chromiumSandbox:true}:{})});
    const page = await browser.newPage();
    if(name==='chromium'){
      const session = await browser.newBrowserCDPSession();
      const {arguments:args} = await session.send('Browser.getBrowserCommandLine');
      if(args.some(a=>/^--(?:no-sandbox|disable-setuid-sandbox|disable-seccomp-filter-sandbox|disable-namespace-sandbox)(?:=|$)/.test(a))) throw Error('Sandbox disabled');
    }
    await page.setContent('<html lang="en"><title>Synthetic</title><body><main><h1>Test</h1><button></button></main></body></html>');
    if(await page.locator('h1').textContent()!=='Test' || await page.evaluate(()=>2+2)!==4) throw Error('DOM/JS');
    await page.screenshot({path:resolve(out,name+'.png')});
    const audit=await new AxeBuilder({page}).analyze();
    if(!audit.violations.some(v=>v.id==='button-name')) throw Error('Expected violation absent');
    results[name]='PASS';
  } catch { results[name]='FAIL'; }
  finally { if(browser) {try{await browser.close()}catch{results[name]='FAIL'}} }
}
fs.writeFileSync(resolve(out,'browser.json'),JSON.stringify(results));
if(Object.values(results).some(v=>v!=='PASS')) process.exitCode=1;
