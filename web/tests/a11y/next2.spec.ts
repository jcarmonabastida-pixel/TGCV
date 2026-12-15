import AxeBuilder from '@axe-core/playwright';
import {test,expect} from '@playwright/test';
for(const lang of ['es','en']) for(const theme of ['light','dark']) {
  test(`NEXT2 accessibility ${lang} ${theme}`,async({page},info)=>{
    await page.addInitScript(t=>localStorage.setItem('starlight-theme',t),theme);
    await page.goto((lang==='en'?'/en':'')+'/library/research/evidence/next2/');
    await page.evaluate(()=>document.fonts.ready);
    const result=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22a','wcag22aa']).analyze();
    await info.attach('axe',{body:JSON.stringify(result,null,2),contentType:'application/json'});
    expect(result.violations).toEqual([]);
  });
}
