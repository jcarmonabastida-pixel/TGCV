import { test, expect } from '@playwright/test';
for (const lang of ['es','en']) {
  for (const theme of ['light','dark','auto']) {
    test(`NEXT2 ${lang} ${theme}`, async ({page}, info) => {
      await page.emulateMedia({colorScheme:'dark'});
      await page.addInitScript(t => localStorage.setItem('starlight-theme',t),theme);
      const route = (lang === 'en' ? '/en' : '') + '/library/research/evidence/next2/';
      expect((await page.goto(route))?.ok()).toBeTruthy();
      await expect(page.locator('h1#_top')).toBeVisible();
      await expect(page.locator('html')).toHaveAttribute('lang',lang);
      await expect(page.locator('html')).toHaveAttribute('data-theme',theme === 'auto' ? 'dark' : theme);
      const body = page.locator('.sl-markdown-content');
      await expect(body).not.toContainText(/TI-001|B196|DEC-WEB-|d717c368|NOT_EXECUTED|C02|C07|C08|C10|C11|C16/);
      const images = body.locator('img');
      await expect(images).toHaveCount(2);
      for (const img of await images.all()) {
        await img.scrollIntoViewIfNeeded();
        await expect.poll(() => img.evaluate((el:HTMLImageElement)=>el.complete && el.naturalWidth>0)).toBe(true);
        await expect(img).toHaveAttribute('alt', /.+/);
      }
      for (const width of [1440,1152,900,390,360]) {
        await page.setViewportSize({width,height:width>=1152?900:width===900?1152:width===390?844:800});
        expect(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth+1)).toBeTruthy();
        await page.screenshot({path:info.outputPath(`${lang}-${theme}-${width}.png`),fullPage:true});
      }
      const other = lang==='es'?'/en'+route:route.replace(/^\/en/,'');
      await test.step('Language switch at 360px without pointer interception', async () => {
        await page.locator('.tgcv-starlight-header').locator(`a[href="${other}"]`).click({timeout:5000});
      });
      await expect(page).toHaveURL(new RegExp(other+'$'));
      await expect(page.locator('html')).toHaveAttribute('data-theme',theme==='auto'?'dark':theme);
    });
  }
}
