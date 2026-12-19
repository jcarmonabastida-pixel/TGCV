import { expect, test } from '@playwright/test';
import { writeFileSync } from 'node:fs';

const widths = [[1920,1080],[1440,900],[1152,900],[768,1024],[390,844]] as const;
const figureCounts = [11,11,12,12,10,33,0];
const routes = [...Array.from({ length: 6 }, (_, i) => 'part-01/ch-0' + (i + 1) + '/'), 'part-01/synthesis/'];

for (const lang of ['es','en'] as const) {
  const base=(lang==='en'?'/en':'')+'/library/book/';
  for (const theme of ['light','dark'] as const) {
    test('Fidelity · all chapter figures and five viewports '+lang+' '+theme, async ({ page }) => {
      test.setTimeout(240_000);
      await page.addInitScript(value=>localStorage.setItem('starlight-theme',value),theme);
      const results=[];
      const errors:string[]=[];
      const unique=new Set<string>();
      page.on('pageerror',error=>errors.push(error.message));
      for(const [i,route] of routes.entries()){
        await page.setViewportSize({width:1440,height:900});
        expect((await page.goto(base+route))?.status(),base+route).toBe(200);
        await expect(page.locator('html')).toHaveAttribute('data-theme',theme);
        const main=page.locator('.sl-markdown-content');
        await expect(main).toBeVisible();
        const images=main.locator('img[src*="/assets/book/"]');
        await expect(images).toHaveCount(figureCounts[i]);
        // Open every generated solution to check all content, including
        // figures and scrollable tables that are initially hidden.
        await main.locator('details.book-solution').evaluateAll(nodes=>nodes.forEach(d=>(d as HTMLDetailsElement).open=true));
        await images.evaluateAll(nodes=>nodes.forEach(n=>(n as HTMLImageElement).loading='eager'));
        await expect.poll(()=>images.evaluateAll(nodes=>nodes.every(n=>{
          const im=n as HTMLImageElement;
          return im.complete && im.naturalWidth>0 && im.alt.trim().length>0;
        })),{timeout:20_000}).toBe(true);
        const srcs=await images.evaluateAll(nodes=>nodes.map(n=>n.getAttribute('src')??''));
        for(const src of srcs){
          expect(src,base+route).toMatch(theme==='dark'?/\.dark\.svg$/:/(?<!\.dark)\.svg$/);
          unique.add(src);
        }
        await page.evaluate(()=>document.fonts.ready);
        const viewports=[];
        for(const [width,height] of widths){
          await page.setViewportSize({width,height});
          await expect.poll(()=>page.evaluate(()=>document.documentElement.scrollWidth-innerWidth),{timeout:5_000}).toBeLessThanOrEqual(1);
          await expect.poll(()=>main.locator('table').evaluateAll(tables=>tables.filter(t=>t.clientWidth>0&&t.scrollWidth>t.clientWidth).every(t=>t.getAttribute('tabindex')==='0'))).toBe(true);
          const scrollable=main.locator('table[tabindex="0"]');
          for(const table of await scrollable.all()){ await table.focus(); await expect(table).toBeFocused(); }
          viewports.push({width,height,scrollableTables:await scrollable.count()});
        }
        results.push({route,figures:srcs.length,viewports});
      }
      expect(unique.size).toBe(89);
      expect(errors).toEqual([]);
      const dir=process.env.TGCV_FIDELITY_EVIDENCE;
      if(dir) writeFileSync(dir+'/render-'+lang+'-'+theme+'.json',JSON.stringify({status:'PASS',lang,theme,uniqueFigures:unique.size,results},null,2)+'\n');
    });
  }
  test('Fidelity · system theme changes '+lang,async ({page})=>{
    await page.emulateMedia({colorScheme:'light'});
    expect((await page.goto(base+routes[0]))?.status()).toBe(200);
    await expect(page.locator('html')).toHaveAttribute('data-theme','light');
    const selector=page.locator('.sl-markdown-content img[src*="/assets/book/"]').first();
    await expect(selector).toHaveAttribute('src',/(?<!\.dark)\.svg$/);
    await page.emulateMedia({colorScheme:'dark'});
    await expect(page.locator('html')).toHaveAttribute('data-theme','dark');
    await expect(selector).toHaveAttribute('src',/\.dark\.svg$/);
  });
}
