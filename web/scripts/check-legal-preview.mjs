import assert from 'node:assert/strict';
import AxeBuilder from '@axe-core/playwright';
import { chromium } from '@playwright/test';
const base = process.env.TGCV_LEGAL_PREVIEW_URL || 'http://127.0.0.1:4363';
const pages = ['terms','privacy','storage','licensing'];
const browser = await chromium.launch();
const results = [];
try {
 for (const locale of ['', 'en/']) {
  const prefix = '/' + locale;
  const context = await browser.newContext();
  const page = await context.newPage();
  const routes = pages.map(p => prefix+'library/legal/'+p+'/');
  for (const route of routes) {
   const response = await page.goto(base+route);
   assert.equal(response.status(),200,route);
   assert.ok(await page.locator('main h1').count(),route+' missing heading');
   assert.equal(await page.locator('html').getAttribute('lang'),locale?'en':'es');
   for (const dest of routes) assert.ok(await page.locator('a[href="'+dest+'"]').count(),route+' missing '+dest);
   if(route.endsWith('/licensing/')) for(const id of ['research-content','software','third-party']) assert.equal(await page.locator('[id="'+id+'"]').count(),1,route+' #'+id);
   const other = (locale ? '/' : '/en/') + 'library/legal/' + route.split('/').filter(Boolean).at(-1) + '/';
   assert.ok(await page.locator('a[href="'+other+'"]').count(),route+' missing language equivalent');
   for (const [width,height] of [[1920,1080],[1440,900],[1152,900],[768,1024],[390,844]]) {
    await page.setViewportSize({width,height});
    for (const theme of ['light','dark']) {
     await page.evaluate(t=>{document.documentElement.dataset.theme=t},theme);
     assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth+1),route+' horizontal overflow '+width+' '+theme);
     const axe = await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
     assert.deepEqual(axe.violations.map(v=>({id:v.id,nodes:v.nodes.map(n=>n.target)})),[],route+' axe '+width+' '+theme);
    }
   }
   await page.keyboard.press('Tab');
   assert.ok(await page.evaluate(()=>document.activeElement!==document.body),route+' keyboard focus');
   results.push({route,status:200,viewports:5,themes:2,axe:'PASS'});
  }
  for(const route of [prefix,prefix+'library/guides/contribution/']) {
   assert.equal((await page.goto(base+route)).status(),200);
   for(const dest of routes) assert.ok(await page.locator('footer a[href^="'+dest+'"]').count(),route+' missing footer '+dest);
   results.push({route,footer:'PASS'});
  }
  const connect = prefix+(locale?'connect/':'conecta/');
  assert.equal((await page.goto(base+connect)).status(),200);
  assert.equal(await page.locator('.contact form').count(),0);
  assert.equal(await page.locator('.contact fieldset[disabled]').count(),1);
  assert.equal(await page.locator('.contact button:enabled, .contact input:enabled, .contact textarea:enabled, .contact select:enabled').count(),0);
  for(const p of ['terms','privacy']) assert.ok(await page.locator('.contact a[href="'+prefix+'library/legal/'+p+'/"]').count());
  await page.goto(base+prefix+'library/guides/contribution/');
  for(const p of ['terms','privacy','licensing']) assert.ok(await page.locator('main a[href="'+prefix+'library/legal/'+p+'/"]').count());
  results.push({connect,contact:'disabled',contextual:'PASS'});
  await context.close();
 }
} finally { await browser.close(); console.log(JSON.stringify(results,null,2)); }
