import { chromium } from 'playwright';
const browser=await chromium.launch({args:['--no-sandbox']});
try {
 for(const lang of ['es','en']){
  const context=await browser.newContext();
  try {
   const page=await context.newPage();
   await page.goto('http://127.0.0.1:4321/'+(lang==='en'?'en/':'')+'library/research/evidence/');
   const result=await page.evaluate(async(lang)=>{
    const pf=await import('/pagefind/pagefind.js');
    await pf.options({language:lang});
    await pf.init();
    const r=await pf.search('Acayucan');
    const excluded=await pf.search('11 kW');
    return {htmlLang:document.documentElement.lang,urls:await Promise.all(r.results.map(async x=>(await x.data()).url)),excluded:await Promise.all(excluded.results.map(async x=>(await x.data()).url))};
   },lang);
   console.log(lang,JSON.stringify(result));
   if(!result.htmlLang.startsWith(lang))throw Error('Incorrect document language '+lang);
   if(!result.urls.some(u=>u.includes('/evidence/empirical-identification')&&(lang==='en'?u.startsWith('/en/'):!u.startsWith('/en/'))))throw Error('Missing localized evidence search '+lang);
   if([...result.urls,...result.excluded].some(u=>u.includes('/evidence/applications-demonstrators')))throw Error('Unexpected S07 result');
  }finally{await context.close();}
 }
}finally{await browser.close();}
