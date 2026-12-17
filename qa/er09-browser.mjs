import {createRequire} from 'node:module';
import path from 'node:path';
import assert from 'node:assert/strict';
const require=createRequire(path.resolve('package.json'));
const {chromium}=require('@playwright/test');
const slugs=["","rust-dynamics","kgfs","c10-s","next2","urban-mexico","software-accessibility","comparative-evidence","transformational-intelligence-programme","empirical-identification","measurement-traceability","possibilities-value","applications-demonstrators"];
const routes=['','en/'].flatMap(l=>slugs.map(s=>'/'+l+'library/research/evidence/'+(s?s+'/':'')));

const browser=await chromium.launch({args:['--no-sandbox']});
try {
for(const width of [390,1440]){const page=await browser.newPage({viewport:{width,height:900}});for(const route of routes){const response=await page.goto('http://127.0.0.1:4321'+route);assert.equal(response.status(),200,route);await page.locator('h1').first().waitFor();for(const theme of ['light','dark']){await page.evaluate(t=>document.documentElement.dataset.theme=t,theme);const result=await page.evaluate(async()=>{const imgs=[...document.querySelectorAll('img[src^="/images/research/editorial/"]')].filter(i=>i.getClientRects().length);await Promise.all(imgs.map(i=>{i.loading='eager';return i.decode().catch(()=>{})}));return {bad:imgs.filter(i=>!i.naturalWidth).map(i=>i.src),overflow:document.documentElement.scrollWidth>innerWidth+2}});assert.deepEqual(result.bad,[],route);assert(!result.overflow,route+' overflow '+width);console.log(route,width,theme,'PASS')}}await page.close()}
}finally{await browser.close()}
