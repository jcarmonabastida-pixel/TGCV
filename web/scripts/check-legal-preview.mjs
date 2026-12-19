import assert from 'node:assert/strict';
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
   results.push({route,status:200});
  }
  for(const route of [prefix,prefix+'library/guides/contribution/']) {
   assert.equal((await page.goto(base+route)).status(),200);
   for(const dest of routes) assert.ok(await page.locator('footer a[href^="'+dest+'"]').count(),route+' missing footer '+dest);
   results.push({route,footer:'PASS'});
  }
  await context.close();
 }
} finally { await browser.close(); console.log(JSON.stringify(results,null,2)); }
